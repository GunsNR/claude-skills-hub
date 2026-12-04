"""Convert the Real-ESRGAN realesr-general-x4v3 .pth checkpoint to ONNX without PyTorch.

    python sr_convert.py realesr-general-x4v3.pth srvgg.onnx

The checkpoint is a zip of pickled tensors. We unpickle it with numpy only and rebuild the
SRVGGNetCompact graph (Conv/PReLU body, pixel shuffle x4, nearest-upsampled skip) with the
onnx helper API, so no torch download is needed (download.pytorch.org is often blocked).
"""
import collections
import pickle
import sys
import zipfile

import numpy as np
import onnx
from onnx import TensorProto, helper, numpy_helper


class _Storage:
    def __init__(self, arr):
        self.arr = arr


def _rebuild(storage, offset, size, stride, *args):
    n = int(np.prod(size)) if size else 1
    flat = storage.arr[offset : offset + n]
    return flat.reshape(size).copy() if size else flat.copy()


class _Unpickler(pickle.Unpickler):
    # Safety: a .pth file is a pickle, and normal unpickling can run arbitrary code.
    # This unpickler resolves ONLY the three names a weights-only checkpoint needs and
    # refuses everything else, so a tampered file fails instead of executing code.
    # Use only the official release file (setup.sh downloads it from the Real-ESRGAN GitHub releases).
    def __init__(self, f, zf, prefix):
        super().__init__(f)
        self.zf, self.prefix = zf, prefix

    def find_class(self, mod, name):
        if mod == "torch._utils" and name == "_rebuild_tensor_v2":
            return _rebuild
        if mod == "collections" and name == "OrderedDict":
            return collections.OrderedDict
        if mod == "torch" and name == "FloatStorage":
            return np.float32
        raise pickle.UnpicklingError(f"refusing to load {mod}.{name} from checkpoint")

    def persistent_load(self, pid):
        _, _dtype, key, _loc, _numel = pid
        raw = self.zf.read(f"{self.prefix}/data/{key}")
        return _Storage(np.frombuffer(raw, dtype=np.float32))


def convert(pth, out):
    zf = zipfile.ZipFile(pth)
    prefix = [n for n in zf.namelist() if n.endswith("data.pkl")][0].rsplit("/", 1)[0]
    sd = _Unpickler(zf.open(f"{prefix}/data.pkl"), zf, prefix).load()
    sd = sd.get("params", sd)
    n_body = max(int(k.split(".")[1]) for k in sd if k.startswith("body."))
    nodes, inits, cur = [], [], "input"
    for i in range(n_body + 1):
        w = sd[f"body.{i}.weight"]
        if w.ndim == 4:
            inits += [numpy_helper.from_array(w, f"w{i}"), numpy_helper.from_array(sd[f"body.{i}.bias"], f"b{i}")]
            nodes.append(helper.make_node("Conv", [cur, f"w{i}", f"b{i}"], [f"c{i}"], pads=[1, 1, 1, 1], kernel_shape=[3, 3]))
            cur = f"c{i}"
        else:  # PReLU slope, shape (C,)
            inits.append(numpy_helper.from_array(w.reshape(-1, 1, 1).astype(np.float32), f"s{i}"))
            nodes.append(helper.make_node("PRelu", [cur, f"s{i}"], [f"p{i}"]))
            cur = f"p{i}"
    nodes.append(helper.make_node("DepthToSpace", [cur], ["ps"], blocksize=4, mode="CRD"))
    inits.append(numpy_helper.from_array(np.array([1, 1, 4, 4], dtype=np.float32), "scales"))
    nodes.append(helper.make_node("Resize", ["input", "", "scales"], ["up"], mode="nearest"))
    nodes.append(helper.make_node("Add", ["ps", "up"], ["output"]))
    graph = helper.make_graph(
        nodes,
        "srvgg",
        [helper.make_tensor_value_info("input", TensorProto.FLOAT, [1, 3, "h", "w"])],
        [helper.make_tensor_value_info("output", TensorProto.FLOAT, [1, 3, "H", "W"])],
        inits,
    )
    model = helper.make_model(graph, opset_imports=[helper.make_opsetid("", 13)])
    model.ir_version = 9  # older onnxruntime builds reject newer IR versions
    onnx.save(model, out)
    print(f"saved {out} ({n_body + 1} body layers)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: sr_convert.py <realesr-general-x4v3.pth> <out.onnx>")
    convert(sys.argv[1], sys.argv[2])
