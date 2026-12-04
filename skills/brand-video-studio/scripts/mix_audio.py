"""Master the voiceover and mix it with music into PROJECT/public/mix.mp3.

    python mix_audio.py PROJECT --duration 27 [--music track.mp3] [--voice-gain 0.65]
                        [--music-gain 0.42] [--delay 0.6] [--fade-out 2.2]

House defaults are the levels Izzy approved on the Rockland Window Covering ad (Nov 2026):
  voice: high-pass 70 Hz, gentle compression, +1 dB presence at 3 kHz, loudness-normalised to
         -15 LUFS, then x0.65 (the "lower the voiceover a solid 35%" request), delayed 0.6 s
  music: x0.42, 0.6 s fade-in, fade-out ending at the last frame, ducked under the voice
         (sidechain, threshold 0.03, ratio 8), looped if shorter than the video
  mix:   limiter at -1 dBFS, stereo. The voice is copied to both channels with pan (not -ac 2),
         because ffmpeg's -ac 2 upmix silently lowers a mono voice by 3 dB.
No music file -> voice-only mix. Only use music Izzy supplied or is licensed to use.
"""
import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from _common import need_tool, run  # noqa: E402

VOICE_CHAIN = (
    "highpass=f=70,"
    "acompressor=threshold=-22dB:ratio=2.2:attack=15:release=160:makeup=2,"
    "equalizer=f=3000:t=q:w=1:g=1,"
    "loudnorm=I=-15:TP=-1.5:LRA=7,"
    "volume={gain},aresample=48000"
)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project")
    ap.add_argument("--duration", type=float, required=True, help="video length in seconds (plan.meta.duration)")
    ap.add_argument("--music", help="licensed music file")
    ap.add_argument("--voice-gain", type=float, default=0.65)
    ap.add_argument("--music-gain", type=float, default=0.42)
    ap.add_argument("--delay", type=float, default=0.6)
    ap.add_argument("--fade-out", type=float, default=2.2)
    ap.add_argument("--no-duck", action="store_true")
    a = ap.parse_args()
    need_tool("ffmpeg")
    proj = pathlib.Path(a.project)
    raw, master = proj / "work" / "vo_raw.wav", proj / "work" / "vo_master.wav"
    out = proj / "public" / "mix.mp3"
    out.parent.mkdir(parents=True, exist_ok=True)
    run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-ac", "1", "-af", VOICE_CHAIN.format(gain=a.voice_gain), str(master)])

    D = a.duration
    ms = int(a.delay * 1000)
    voice = f"[0:a]adelay={ms}|{ms},apad=whole_dur={D},pan=stereo|c0=c0|c1=c0"
    if not a.music:
        fc = f"{voice},alimiter=limit=0.89:level=disabled[out]"
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(master)]
    else:
        fo = max(0.0, D - a.fade_out)
        music = (
            f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{D},"
            f"volume={a.music_gain},afade=t=in:d=0.6,afade=t=out:st={fo}:d={a.fade_out}"
        )
        if a.no_duck:
            fc = f"{voice}[vo];{music}[md];[vo][md]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89:level=disabled[out]"
        else:
            fc = (
                f"{voice},asplit=2[vo][key];{music}[m];"
                "[m][key]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=400[md];"
                "[vo][md]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89:level=disabled[out]"
            )
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(master), "-stream_loop", "-1", "-i", str(pathlib.Path(a.music).expanduser())]
    run(cmd + ["-filter_complex", fc, "-map", "[out]", "-t", str(D), "-ar", "48000", "-b:a", "192k", str(out)])

    stats = run(["ffmpeg", "-nostats", "-i", str(out), "-af", "volumedetect", "-f", "null", "-"]).stderr
    mean = [l.split(":")[-1].strip() for l in stats.splitlines() if "mean_volume" in l]
    peak = [l.split(":")[-1].strip() for l in stats.splitlines() if "max_volume" in l]
    print(f"wrote {out}  ({D}s, music: {'yes' if a.music else 'none'}, voice x{a.voice_gain}, music x{a.music_gain})")
    print(f"mean {mean[0] if mean else '?'}  peak {peak[0] if peak else '?'}  (approved RWC mix: mean about -20 dB, peak about -5 dB)")


if __name__ == "__main__":
    main()
