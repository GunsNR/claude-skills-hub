import React from "react";
import {
  AbsoluteFill,
  Img,
  Interactive,
  interpolate,
  Sequence,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Audio, Video } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import type { Caption } from "@remotion/captions";
import planJson from "./plan.json";
import captionsJson from "./captions.json";
import assetsJson from "./assets.json";
import fontsJson from "./fonts.json";
import { STYLES } from "./styles";
import type { Chip, CtaScene, EndCard, Enter, KineticScene, Plan, Scene, Stat, TextLine, TimeRef } from "./types";

// ============================================================ data
const plan = planJson as unknown as Plan;
const captions = captionsJson as unknown as Caption[];
const assets = assetsJson as unknown as Record<string, { w: number; h: number }>;
const fonts = fontsJson as unknown as { family: string; weight: string; style: string; file: string }[];
const S = STYLES[plan.meta.style] ?? STYLES["luxury-editorial"];

fonts.forEach((f) =>
  loadFont({ family: f.family, url: staticFile(`fonts/${f.file}`), weight: f.weight, style: f.style }),
);

const DISPLAY = `"${plan.brand.fonts.display.family}", Georgia, serif`;
const BODY = `"${plan.brand.fonts.body.family}", Arial, sans-serif`;
const C = plan.brand.colors;
const PRIMARY = C.primary;
const ACCENT = C.accent;
const LIGHT = C.light;
const ACCENT_DARK = C.accentDark ?? C.accent;
const TEXT = C.text ?? "#FFFFFF";
const CLAMP = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// ============================================================ helpers
const rgb = (hex: string): [number, number, number] => {
  const h = hex.replace("#", "");
  const full = h.length === 3 ? h.split("").map((x) => x + x).join("") : h;
  const n = parseInt(full.slice(0, 6), 16);
  return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
};
const rgba = (hex: string, a: number) => `rgba(${rgb(hex).join(",")},${a})`;
const luminance = (hex: string) => {
  const [r, g, b] = rgb(hex).map((v) => {
    const s = v / 255;
    return s <= 0.03928 ? s / 12.92 : ((s + 0.055) / 1.055) ** 2.4;
  });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};
// readable text colour on a given background
const onColor = (bg: string) => (luminance(bg) > 0.4 ? PRIMARY : "#FFFFFF");

const norm = (s: string) => s.toLowerCase().replace(/[^a-z0-9'&+-]/g, "");

// Resolve a TimeRef to seconds. A word that cannot be found is a planning error,
// so it fails loudly instead of silently mistiming an animation.
const tt = (ref: TimeRef | undefined, fallback = 0): number => {
  if (ref === undefined) return fallback;
  if (typeof ref === "number") return ref;
  let idx = -1;
  if (typeof ref.word === "number") idx = ref.word;
  else {
    const target = norm(ref.word);
    let n = 0;
    for (let i = 0; i < captions.length; i++) {
      if (norm(captions[i].text) === target && ++n === (ref.occurrence ?? 1)) {
        idx = i;
        break;
      }
    }
  }
  if (idx < 0 || idx >= captions.length) {
    throw new Error(`plan.json: word ${JSON.stringify(ref.word)} not found in captions.json`);
  }
  const c = captions[idx];
  return (ref.edge === "end" ? c.endMs : c.startMs) / 1000 + (ref.offset ?? 0);
};

type Layout = { W: number; H: number; kind: "tall" | "square" | "wide"; u: number };
const useLayout = (): Layout => {
  const { width: W, height: H } = useVideoConfig();
  const r = H / W;
  const kind = r >= 1.3 ? "tall" : r > 0.8 ? "square" : "wide";
  const u = kind === "tall" ? Math.min(W / 1080, H / 1836) : kind === "square" ? H / 1350 : H / 1080;
  return { W, H, kind, u };
};

// font size that keeps one line of text inside maxWidth
const fit = (text: string, base: number, maxWidth: number, charW: number) =>
  Math.min(base, maxWidth / Math.max(1, text.length * charW));

const rise = (frame: number, start: number, dist: number) => ({
  opacity: interpolate(frame, [start, start + 9], [0, 1], CLAMP),
  translate: interpolate(frame, [start, start + 18], [`0px ${dist}px`, "0px 0px"], { ...CLAMP, easing: S.ease }),
});

// "+" and "&" read nicer in the accent colour
const accentSymbols = (text: string) =>
  text.split(/([&+])/).map((part, i) =>
    part === "&" || part === "+" ? (
      <span key={i} style={{ color: ACCENT }}>
        {part}
      </span>
    ) : (
      <React.Fragment key={i}>{part}</React.Fragment>
    ),
  );

const endCardStart = plan.endCard ? tt(plan.endCard.start) : Infinity;

// ============================================================ backgrounds
const Scrim: React.FC = () => {
  const { kind } = useLayout();
  const k = S.scrim / 0.9;
  const a = (x: number) => rgba(PRIMARY, Math.min(1, x * k));
  const g =
    kind === "wide"
      ? `linear-gradient(180deg, ${a(0.5)} 0%, ${a(0)} 25%, ${a(0)} 50%, ${a(0.6)} 75%, ${a(0.92)} 100%)`
      : `linear-gradient(180deg, ${a(0.55)} 0%, ${a(0)} 22%, ${a(0)} 40%, ${a(0.62)} 62%, ${a(0.92)} 100%)`;
  return <AbsoluteFill style={{ background: g }} />;
};

const Photo: React.FC<{ src: string; pan?: [number, number]; zoom?: [number, number]; dur: number }> = ({
  src,
  pan,
  zoom,
  dur,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { W, H } = useLayout();
  const meta = assets[src];
  const ar = meta ? meta.w / meta.h : W / H;
  const p = interpolate(frame, [0, dur * fps], [0, 1], { ...CLAMP, easing: S.soft });
  const [p0, p1] = pan ?? [0.5, 0.5];
  const [z0, z1] = zoom ?? [1, 1.08];
  const pp = p0 + (p1 - p0) * p;
  let w = W;
  let h = H;
  let left = 0;
  let top = 0;
  if (ar > W / H) {
    h = H;
    w = H * ar;
    left = -(w - W) * pp;
  } else {
    w = W;
    h = W / ar;
    top = -(h - H) * pp;
  }
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: PRIMARY }}>
      <Img
        src={staticFile(src)}
        style={{
          position: "absolute",
          left,
          top,
          width: w,
          height: h,
          transformOrigin: `${W / 2 - left}px ${H / 2 - top}px`,
          scale: String(z0 + (z1 - z0) * p),
        }}
      />
      <Scrim />
    </AbsoluteFill>
  );
};

const Clip: React.FC<{ src: string; trimStart?: number; playbackRate?: number }> = ({ src, trimStart, playbackRate }) => {
  const { fps } = useVideoConfig();
  const { W, H } = useLayout();
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: PRIMARY }}>
      <Video
        src={staticFile(src)}
        objectFit="cover"
        volume={0}
        trimBefore={Math.round((trimStart ?? 0) * fps)}
        playbackRate={playbackRate ?? 1}
        style={{ width: W, height: H }}
      />
      <Scrim />
    </AbsoluteFill>
  );
};

// ============================================================ scene wrapper
const SceneInner: React.FC<{ enter: Enter; children: React.ReactNode }> = ({ enter, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const e = enter === "none" ? 1 : interpolate(frame, [0, S.enterSeconds * fps], [0, 1], { ...CLAMP, easing: S.soft });
  const style: React.CSSProperties = {};
  if (enter === "fade") style.opacity = e;
  if (enter === "zoom") {
    style.opacity = e;
    style.scale = String(1.06 - 0.06 * e);
  }
  if (enter === "wipeUp") style.clipPath = `inset(${(1 - e) * 100}% 0 0 0)`;
  if (enter === "wipeLeft") style.clipPath = `inset(0 0 0 ${(1 - e) * 100}%)`;
  if (enter === "slideUp") {
    style.opacity = e;
    style.translate = `0px ${(1 - e) * 8}%`;
  }
  if (enter === "blur") {
    style.opacity = e;
    style.filter = `blur(${(1 - e) * 18}px)`;
  }
  return <AbsoluteFill style={style}>{children}</AbsoluteFill>;
};

const Timed: React.FC<{ start: number; end: number; children: React.ReactNode }> = ({ start, end, children }) => {
  const { fps } = useVideoConfig();
  return (
    <Sequence from={Math.round(start * fps)} durationInFrames={Math.max(1, Math.round((end - start) * fps))} layout="none">
      {children}
    </Sequence>
  );
};

// ============================================================ stat badge (count-up ring)
const StatBadge: React.FC<{ stat: Stat; sceneStart: number }> = ({ stat, sceneStart }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { W, H, kind, u } = useLayout();
  const t0 = (tt(stat.at) - sceneStart) * fps;
  const value = interpolate(frame, [t0, t0 + 0.9 * fps], [0, stat.value], { ...CLAMP, easing: S.ease });
  const shown = `${stat.prefix ?? ""}${value.toFixed(stat.decimals ?? 0)}${stat.suffix ?? ""}`;
  const finalText = `${stat.prefix ?? ""}${stat.value.toFixed(stat.decimals ?? 0)}${stat.suffix ?? ""}`;
  const size = 290 * u;
  const R = 118 * u;
  const circ = 2 * Math.PI * R;
  const draw = interpolate(frame, [t0, t0 + 1.1 * fps], [0, 1], { ...CLAMP, easing: S.soft });
  const pos =
    kind === "tall" ? { left: 64 * u, top: 0.283 * H } : kind === "square" ? { left: 64 * u, top: 0.22 * H } : { left: 0.06 * W, top: 0.3 * H };
  const numSize = Math.min(104 * u, (size * 0.72) / (finalText.length * 0.52));
  return (
    <Interactive.Div
      name="Stat badge"
      style={{
        position: "absolute",
        ...pos,
        width: size,
        height: size,
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        opacity: interpolate(frame, [t0, t0 + 8], [0, 1], CLAMP),
        scale: interpolate(frame, [t0, t0 + 16], [0.7, 1], { ...CLAMP, easing: S.ease }),
      }}
    >
      <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`} style={{ position: "absolute" }}>
        <circle cx={size / 2} cy={size / 2} r={R + 14 * u} fill={rgba(PRIMARY, 0.82)} />
        <circle cx={size / 2} cy={size / 2} r={R} fill="none" stroke="rgba(255,255,255,0.18)" strokeWidth={9 * u} />
        <circle
          cx={size / 2}
          cy={size / 2}
          r={R}
          fill="none"
          stroke={ACCENT}
          strokeWidth={9 * u}
          strokeLinecap="round"
          strokeDasharray={circ}
          strokeDashoffset={circ * (1 - draw)}
          transform={`rotate(-90 ${size / 2} ${size / 2})`}
        />
      </svg>
      <div style={{ position: "relative", zIndex: 2, textAlign: "center", color: TEXT, lineHeight: 1 }}>
        <div style={{ fontFamily: DISPLAY, fontWeight: S.headline.weight, fontSize: numSize, color: ACCENT }}>{shown}</div>
        <div style={{ fontFamily: BODY, fontWeight: 700, fontSize: 28 * u, letterSpacing: 6 * u, marginTop: 6 * u }}>
          {stat.label}
        </div>
      </div>
    </Interactive.Div>
  );
};

// ============================================================ kinetic type card
const Kinetic: React.FC<{ scene: KineticScene; start: number }> = ({ scene, start }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { W, H, kind, u } = useLayout();
  const rel = (line: TextLine | undefined) => ((line?.at !== undefined ? tt(line.at) : start) - start) * fps;
  const bgKind = scene.background ?? "primary";
  const bg =
    bgKind === "accent"
      ? ACCENT
      : bgKind === "light"
        ? `linear-gradient(180deg, ${LIGHT} 0%, ${rgba(PRIMARY, 0.06)} 100%), ${LIGHT}`
        : `radial-gradient(circle at 50% 30%, ${rgba(ACCENT, 0.22)} 0%, ${PRIMARY} 72%)`;
  const ink = bgKind === "primary" ? TEXT : onColor(bgKind === "accent" ? ACCENT : LIGHT);
  const accentInk = bgKind === "accent" ? ink : bgKind === "light" ? ACCENT_DARK : ACCENT;
  const base = (kind === "tall" ? 150 : 120) * u * S.headline.scale;
  const maxW = kind === "wide" ? W * 0.7 : W - 140 * u;
  const charW = S.headline.upper ? 0.62 : 0.55;
  const firstLine = scene.lines[0];
  const lineGrow = interpolate(frame, [rel(firstLine), rel(firstLine) + 18], [0, 1], { ...CLAMP, easing: S.ease });
  return (
    <AbsoluteFill
      style={{
        background: bg,
        color: ink,
        display: "flex",
        flexDirection: "column",
        justifyContent: "center",
        alignItems: "center",
        textAlign: "center",
        paddingBottom: kind === "wide" ? 0.12 * H : 0.14 * H,
        paddingLeft: 70 * u,
        paddingRight: 70 * u,
      }}
    >
      {scene.eyebrow ? (
        <Interactive.Div
          name="Eyebrow"
          style={{ fontFamily: BODY, fontWeight: 700, fontSize: 30 * u, letterSpacing: 10 * u, color: accentInk, marginBottom: 24 * u, ...rise(frame, rel(scene.eyebrow), 60 * u) }}
        >
          {scene.eyebrow.text}
        </Interactive.Div>
      ) : null}
      {scene.lines.map((line, i) => (
        <Interactive.Div
          key={i}
          name={`Line ${i + 1}`}
          style={{
            fontFamily: DISPLAY,
            fontWeight: line.italic ? S.caption.emWeight : S.headline.weight,
            fontStyle: line.italic ? "italic" : "normal",
            textTransform: S.headline.upper ? "uppercase" : "none",
            letterSpacing: S.headline.tracking * u,
            fontSize: fit(line.text, line.text.length <= 2 ? base * 0.75 : base, maxW, charW),
            lineHeight: 1.05,
            color: line.accent ? accentInk : ink,
            ...rise(frame, rel(line), 60 * u),
          }}
        >
          {line.text}
        </Interactive.Div>
      ))}
      <div style={{ height: 5 * u, width: 520 * u * lineGrow, background: accentInk, margin: `${46 * u}px auto 0`, borderRadius: 3 }} />
      {scene.footer ? (
        <Interactive.Div
          name="Footer"
          style={{
            marginTop: 40 * u,
            fontFamily: BODY,
            fontWeight: 700,
            fontSize: fit(scene.footer.text, 46 * u, maxW, 0.72),
            letterSpacing: 6 * u,
            textTransform: "uppercase",
            ...rise(frame, rel(scene.footer), 60 * u),
          }}
        >
          {accentSymbols(scene.footer.text)}
        </Interactive.Div>
      ) : null}
    </AbsoluteFill>
  );
};

// ============================================================ CTA headline
const CtaHeadline: React.FC<{ scene: CtaScene; start: number }> = ({ scene, start }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { W, H, kind, u } = useLayout();
  const rel = (line: TextLine | undefined) => ((line?.at !== undefined ? tt(line.at) : start) - start) * fps;
  const pos = kind === "tall" ? { left: 70 * u, top: 0.234 * H } : kind === "square" ? { left: 70 * u, top: 0.16 * H } : { left: 0.06 * W, top: 0.2 * H };
  const base = (kind === "tall" ? 138 : 120) * u * S.headline.scale;
  const maxW = kind === "wide" ? W * 0.6 : W - 140 * u;
  const charW = S.headline.upper ? 0.62 : 0.55;
  return (
    <>
      <AbsoluteFill
        style={{
          background: `linear-gradient(180deg, ${rgba(PRIMARY, 0.78)} 0%, ${rgba(PRIMARY, 0.55)} 35%, ${rgba(PRIMARY, 0)} 62%)`,
        }}
      />
      <div style={{ position: "absolute", ...pos }}>
        {scene.label ? (
          <Interactive.Div
            name="CTA label"
            style={{
              fontFamily: BODY,
              fontWeight: 700,
              fontSize: 30 * u,
              letterSpacing: 9 * u,
              color: ACCENT,
              marginBottom: 18 * u,
              textTransform: "uppercase",
              opacity: interpolate(frame, [rel(scene.label), rel(scene.label) + 8], [0, 1], CLAMP),
            }}
          >
            {scene.label.text}
          </Interactive.Div>
        ) : null}
        {scene.lines.map((line, i) => (
          <Interactive.Div
            key={i}
            name={`CTA ${line.text}`}
            style={{
              fontFamily: DISPLAY,
              fontWeight: S.headline.weight,
              fontStyle: line.italic ? "italic" : "normal",
              textTransform: S.headline.upper ? "uppercase" : "none",
              letterSpacing: S.headline.tracking * u,
              fontSize: fit(line.text, base, maxW, charW),
              lineHeight: 1.04,
              color: line.accent ? ACCENT : TEXT,
              textShadow: "0 4px 6px rgba(0,0,0,0.5), 0 6px 34px rgba(0,0,0,0.7)",
              ...rise(frame, rel(line), 70 * u),
            }}
          >
            {line.text}
          </Interactive.Div>
        ))}
      </div>
    </>
  );
};

// ============================================================ scene router
const SceneView: React.FC<{ scene: Scene; start: number; end: number }> = ({ scene, start, end }) => {
  const { kind } = useLayout();
  const dur = end - start;
  if (scene.type === "photo")
    return (
      <>
        <Photo src={scene.src} pan={scene.panBy?.[kind] ?? scene.pan} zoom={scene.zoom} dur={dur} />
        {scene.stat ? <StatBadge stat={scene.stat} sceneStart={start} /> : null}
      </>
    );
  if (scene.type === "video")
    return (
      <>
        <Clip src={scene.src} trimStart={scene.trimStart} playbackRate={scene.playbackRate} />
        {scene.stat ? <StatBadge stat={scene.stat} sceneStart={start} /> : null}
      </>
    );
  if (scene.type === "kinetic") return <Kinetic scene={scene} start={start} />;
  return (
    <>
      {scene.src ? (
        <Photo src={scene.src} pan={scene.panBy?.[kind] ?? scene.pan} zoom={scene.zoom} dur={dur} />
      ) : (
        <AbsoluteFill style={{ background: `radial-gradient(circle at 30% 20%, ${rgba(ACCENT, 0.25)} 0%, ${PRIMARY} 70%)` }} />
      )}
      <CtaHeadline scene={scene} start={start} />
    </>
  );
};

// ============================================================ feature chips
const ChipInner: React.FC<{ chip: Chip; dur: number }> = ({ chip, dur }) => {
  const frame = useCurrentFrame();
  const { W, H, kind, u } = useLayout();
  const slot = chip.slot ?? 0;
  const pos =
    kind === "tall"
      ? { left: 64 * u, top: 0.218 * H + slot * 100 * u }
      : kind === "square"
        ? { left: 64 * u, top: 0.16 * H + slot * 86 * u }
        : { left: 0.045 * W, top: 0.22 * H + slot * 90 * u };
  const base: React.CSSProperties = {
    position: "absolute",
    ...pos,
    display: "flex",
    alignItems: "center",
    gap: 16 * u,
    fontFamily: BODY,
    fontSize: 32 * u,
    whiteSpace: "nowrap",
    boxShadow: "0 10px 30px rgba(0,0,0,0.35)",
    opacity: interpolate(frame, [0, 8, dur - 8, dur], [0, 1, 1, 0], CLAMP),
    translate: interpolate(frame, [0, 14], [`${-60 * u}px 0px`, "0px 0px"], { ...CLAMP, easing: S.ease }),
  };
  const pop = interpolate(frame, [0, 14], [0.2, 1], { ...CLAMP, easing: S.ease });
  let style: React.CSSProperties;
  let icon: React.ReactNode = null;
  if (S.chip === "solid-block") {
    style = { ...base, padding: `${16 * u}px ${28 * u}px`, borderRadius: 8 * u, background: ACCENT, color: onColor(ACCENT), fontWeight: 800, letterSpacing: 2 * u, textTransform: "uppercase" };
  } else if (S.chip === "glass-card") {
    style = { ...base, padding: `${16 * u}px ${28 * u}px ${16 * u}px ${22 * u}px`, borderRadius: 20 * u, background: `linear-gradient(135deg, ${rgba(PRIMARY, 0.62)}, ${rgba(PRIMARY, 0.42)})`, border: "1.5px solid rgba(255,255,255,0.32)", backdropFilter: "blur(14px)", color: TEXT, fontWeight: 600 };
    icon = <span style={{ width: 14 * u, height: 14 * u, borderRadius: 7 * u, background: ACCENT, boxShadow: `0 0 16px ${ACCENT}`, scale: String(pop) }} />;
  } else if (S.chip === "check-tag") {
    style = { ...base, padding: `${14 * u}px ${28 * u}px ${14 * u}px ${16 * u}px`, borderRadius: 12 * u, background: "#FFFFFF", color: PRIMARY, fontWeight: 800, letterSpacing: 1.5 * u, textTransform: "uppercase" };
    icon = (
      <span
        style={{
          width: 40 * u,
          height: 40 * u,
          borderRadius: 20 * u,
          background: ACCENT,
          color: onColor(ACCENT),
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontSize: 26 * u,
          scale: String(pop),
        }}
      >
        ✓
      </span>
    );
  } else {
    style = { ...base, padding: `${16 * u}px ${30 * u}px ${16 * u}px ${22 * u}px`, borderRadius: 999, background: rgba(PRIMARY, 0.62), border: `2px solid ${ACCENT}`, backdropFilter: "blur(10px)", color: TEXT, fontWeight: 700, letterSpacing: 3 * u, textTransform: "uppercase" };
    icon = <span style={{ width: 16 * u, height: 16 * u, borderRadius: 8 * u, background: ACCENT, boxShadow: `0 0 14px ${ACCENT}`, scale: String(pop) }} />;
  }
  return (
    <Interactive.Div name={`Tag: ${chip.text}`} style={style}>
      {icon}
      {chip.text}
    </Interactive.Div>
  );
};

const Chips: React.FC = () => {
  const { fps } = useVideoConfig();
  return (
    <>
      {(plan.chips ?? []).map((chip, i) => {
        const at = tt(chip.at);
        const until = Math.min(tt(chip.until), endCardStart);
        const dur = Math.max(10, Math.round((until - at) * fps));
        return (
          <Sequence key={i} from={Math.round(at * fps)} durationInFrames={dur} layout="none">
            <ChipInner chip={chip} dur={dur} />
          </Sequence>
        );
      })}
    </>
  );
};

// ============================================================ word-synced subtitles
type Page = { words: Caption[]; start: number; end: number };
const PAGES: Page[] = (() => {
  const pages: Page[] = [];
  let cur: Caption[] = [];
  captions.forEach((c, i) => {
    cur.push(c);
    if (c.pageBreakAfter || i === captions.length - 1) {
      pages.push({ words: cur, start: cur[0].startMs / 1000, end: cur[cur.length - 1].endMs / 1000 });
      cur = [];
    }
  });
  return pages;
})();
const EMPHASIS = new Set((plan.captions?.emphasis ?? []).map(norm));

const SubtitlePage: React.FC<{ page: Page; startAbs: number; endAbs: number }> = ({ page, startAbs, endAbs }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { W, H, kind, u } = useLayout();
  const cs = S.caption;
  const dur = Math.round((endAbs - startAbs) * fps);
  const nowAbs = startAbs + frame / fps;
  const size = cs.size * u * (kind === "square" ? 0.85 : kind === "wide" ? 0.9 : 1);
  const pos =
    kind === "tall"
      ? { left: 70 * u, right: 70 * u, bottom: 0.163 * H }
      : kind === "square"
        ? { left: 60 * u, right: 60 * u, bottom: 0.09 * H }
        : { left: 0.14 * W, right: 0.14 * W, bottom: 0.08 * H };
  return (
    <Interactive.Div
      name="Subtitle"
      style={{
        position: "absolute",
        ...pos,
        display: "flex",
        flexWrap: "wrap",
        justifyContent: "center",
        alignItems: "baseline",
        rowGap: 6 * u,
        columnGap: 18 * u,
        textAlign: "center",
        opacity: interpolate(frame, [0, 6, dur - 6, dur], [0, 1, 1, 0], CLAMP),
        translate: interpolate(frame, [0, 10], [`0px ${26 * u}px`, "0px 0px"], { ...CLAMP, easing: S.ease }),
      }}
    >
      {page.words.map((w, i) => {
        const text = w.text.trim();
        const em = EMPHASIS.has(norm(text));
        const spoken = nowAbs >= w.startMs / 1000 - 0.02;
        const active = spoken && nowAbs < w.endMs / 1000;
        const pop = interpolate(nowAbs, [w.startMs / 1000, w.startMs / 1000 + 0.18], [0.92, 1], { ...CLAMP, easing: S.ease });
        const serifEm = em && cs.emphasis === "display-italic";
        const boxEm = em && cs.emphasis === "accent-box";
        const boxActive = active && cs.active === "box";
        const style: React.CSSProperties = {
          display: "inline-block",
          fontFamily: serifEm ? DISPLAY : cs.font === "display" ? DISPLAY : BODY,
          fontStyle: serifEm ? "italic" : "normal",
          fontWeight: serifEm ? cs.emWeight : cs.weight,
          fontSize: serifEm ? size * 1.14 : size,
          lineHeight: 1.12,
          letterSpacing: serifEm ? 0 : 0.5 * u,
          textTransform: cs.upper ? "uppercase" : "none",
          color: em || (active && cs.active === "accent") ? ACCENT : TEXT,
          opacity: cs.dimUnspoken && !spoken ? 0.4 : 1,
          scale: String(active && cs.active !== "box" ? 1.06 : pop),
          textShadow: cs.stroke ? "none" : "0 2px 4px rgba(0,0,0,0.55), 0 4px 28px rgba(0,0,0,0.85)",
        };
        if (cs.stroke) {
          style.WebkitTextStroke = `${7 * u}px #000`;
          style.paintOrder = "stroke fill";
        }
        if (boxEm || boxActive) {
          const bgc = boxActive ? ACCENT : rgba(ACCENT, 0.9);
          style.background = bgc;
          style.color = onColor(ACCENT);
          style.padding = `0 ${12 * u}px`;
          style.borderRadius = 10 * u;
          style.WebkitTextStroke = undefined;
          style.textShadow = "none";
        }
        return (
          <span key={i} style={style}>
            {text}
          </span>
        );
      })}
    </Interactive.Div>
  );
};

const Subtitles: React.FC = () => {
  const { fps } = useVideoConfig();
  if (plan.captions?.show === false) return null;
  return (
    <>
      {PAGES.map((p, i) => {
        const nextStart = i + 1 < PAGES.length ? PAGES[i + 1].start : Infinity;
        const startAbs = p.start - 0.1;
        const endAbs = Math.min(p.end + 0.28, nextStart - 0.02, endCardStart);
        if (startAbs >= endCardStart) return null;
        return (
          <Sequence key={i} from={Math.round(startAbs * fps)} durationInFrames={Math.max(8, Math.round((endAbs - startAbs) * fps))} layout="none">
            <SubtitlePage page={p} startAbs={startAbs} endAbs={endAbs} />
          </Sequence>
        );
      })}
    </>
  );
};

// ============================================================ logo
const LogoBox: React.FC<{ size: number; card: "white" | "dark" | "none"; shadow?: string }> = ({ size, card, shadow }) => {
  const logo = plan.brand.logo;
  if (!logo) return null;
  const meta = assets[logo.src];
  const ar = meta ? meta.w / meta.h : 1;
  const square = ar > 0.87 && ar < 1.15;
  const h = square ? size : size * 0.62;
  const w = square ? size : Math.min(h * ar + size * 0.16, size * 2.4);
  return (
    <div
      style={{
        width: w,
        height: h,
        borderRadius: size * 0.16,
        overflow: "hidden",
        background: card === "white" ? "#FFFFFF" : card === "dark" ? PRIMARY : "transparent",
        boxShadow: card === "none" ? "none" : shadow,
        padding: square || card === "none" ? 0 : size * 0.08,
        boxSizing: "border-box",
        filter: card === "none" ? "drop-shadow(0 6px 18px rgba(0,0,0,0.45))" : undefined,
      }}
    >
      <Img src={staticFile(logo.src)} style={{ width: "100%", height: "100%", objectFit: "contain" }} />
    </div>
  );
};

const LogoBug: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { W, H, kind, u } = useLayout();
  if (!plan.brand.logo || plan.logoBug?.show === false) return null;
  const outAt = Math.min(endCardStart, plan.meta.duration) * fps;
  const size = (kind === "tall" ? 190 : 130) * u;
  const pos: React.CSSProperties =
    kind === "wide"
      ? { left: 0.04 * W, top: 0.06 * H }
      : { left: 0, right: 0, top: kind === "tall" ? 0.082 * H : 0.035 * H, display: "flex", justifyContent: "center" };
  return (
    <Interactive.Div
      name="Logo"
      style={{
        position: "absolute",
        ...pos,
        opacity: interpolate(frame, [0.2 * fps, 0.7 * fps, outAt - 6, outAt + 6], [0, 1, 1, 0], CLAMP),
        scale: interpolate(frame, [0.2 * fps, 0.9 * fps], [0.8, 1], { ...CLAMP, easing: S.ease }),
      }}
    >
      <LogoBox size={size} card={plan.brand.logo.card ?? S.logoCard} shadow="0 14px 40px rgba(0,0,0,0.4)" />
    </Interactive.Div>
  );
};

// ============================================================ end card (static hold)
const EndCardView: React.FC<{ card: EndCard }> = ({ card }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { W, H, kind, u } = useLayout();
  // enters over 0.4s, then nothing moves: the viewer gets a clean, readable hold
  const e = interpolate(frame, [0, 0.4 * fps], [0, 1], { ...CLAMP, easing: S.soft });
  const theme = card.theme ?? S.endCard;
  const light = theme === "light";
  const ink = light ? PRIMARY : TEXT;
  const muted = light ? rgba(PRIMARY, 0.68) : "rgba(255,255,255,0.74)";
  const accentInk = light ? ACCENT_DARK : ACCENT;
  const boxBg = light ? PRIMARY : ACCENT;
  const boxInk = light ? "#FFFFFF" : onColor(ACCENT);
  const boxLabel = light ? ACCENT : rgba(onColor(ACCENT) === "#FFFFFF" ? "#FFFFFF" : PRIMARY, 0.78);
  const colW = kind === "wide" ? W * 0.42 : W - 120 * u;
  const primary = card.action?.primary ?? "";

  const headBlock = (
    <div style={{ textAlign: "center", width: colW }}>
      {card.eyebrow ? (
        <div style={{ fontWeight: 700, fontSize: 28 * u, letterSpacing: 8 * u, color: accentInk, textTransform: "uppercase" }}>{card.eyebrow}</div>
      ) : null}
      <div
        style={{
          fontFamily: DISPLAY,
          fontWeight: S.headline.weight,
          textTransform: S.headline.upper ? "uppercase" : "none",
          fontSize: Math.min(112 * u * S.headline.scale, ...card.headline.map((l) => colW / (l.length * (S.headline.upper ? 0.6 : 0.52)))),
          lineHeight: 1.05,
          marginTop: 22 * u,
          color: ink,
        }}
      >
        {card.headline.map((l, i) => (
          <div key={i}>{l}</div>
        ))}
      </div>
      {card.sub ? <div style={{ fontWeight: 500, fontSize: 32 * u, marginTop: 24 * u, color: muted, lineHeight: 1.3 }}>{card.sub}</div> : null}
    </div>
  );

  const actionBox = card.action ? (
    <div
      style={{
        width: colW,
        boxSizing: "border-box",
        borderRadius: 36 * u,
        background: boxBg,
        color: boxInk,
        padding: `${40 * u}px ${30 * u}px ${38 * u}px`,
        textAlign: "center",
        boxShadow: `0 22px 50px ${rgba(PRIMARY, 0.28)}`,
      }}
    >
      <div style={{ fontWeight: 700, fontSize: 28 * u, letterSpacing: 10 * u, color: boxLabel, textTransform: "uppercase" }}>{card.action.label}</div>
      <div style={{ fontWeight: 800, fontSize: fit(primary, 112 * u, colW - 80 * u, 0.6), letterSpacing: 1, marginTop: 8 * u, whiteSpace: "nowrap" }}>
        {primary}
      </div>
      {card.action.lines?.length ? (
        <>
          <div style={{ height: 2, background: light ? "rgba(255,255,255,0.18)" : rgba(boxInk === "#FFFFFF" ? "#FFFFFF" : PRIMARY, 0.2), margin: `${26 * u}px ${60 * u}px` }} />
          {card.action.lines.map((l, i) => (
            <div key={i} style={{ fontWeight: i === 0 ? 600 : 500, fontSize: fit(l, (i === 0 ? 40 : 34) * u, colW - 80 * u, 0.55), marginTop: i === 0 ? 0 : 10 * u, opacity: i === 0 ? 1 : 0.82 }}>
              {l}
            </div>
          ))}
        </>
      ) : null}
    </div>
  ) : null;

  const proofBlock =
    (card.checklist?.length || card.rating || card.footer) ? (
      <div style={{ width: colW, display: "flex", flexDirection: "column", alignItems: "center" }}>
        {kind !== "square" && card.checklist?.length ? (
          <div style={{ marginBottom: 28 * u }}>
            {card.checklist.slice(0, 3).map((t) => (
              <div key={t} style={{ display: "flex", alignItems: "center", gap: 20 * u, fontWeight: 700, fontSize: fit(t, 34 * u, colW - 120 * u, 0.56), height: 58 * u, color: ink }}>
                <span style={{ color: accentInk, fontSize: 38 * u }}>✓</span>
                {t}
              </div>
            ))}
          </div>
        ) : null}
        {card.rating ? (
          <div style={{ fontWeight: 700, fontSize: 30 * u, letterSpacing: 1, color: ink }}>
            <span style={{ color: accentInk }}>★★★★★</span> {card.rating}
          </div>
        ) : null}
        {card.footer ? (
          <div style={{ fontWeight: 600, fontSize: fit(card.footer, 22 * u, colW, 0.78), letterSpacing: 2.5 * u, marginTop: 14 * u, color: muted, textAlign: "center", textTransform: "uppercase", whiteSpace: "nowrap" }}>
            {card.footer}
          </div>
        ) : null}
      </div>
    ) : null;

  const logoSize = (kind === "tall" ? 330 : kind === "square" ? 220 : 260) * u;
  const surface = light
    ? `linear-gradient(180deg, ${LIGHT} 0%, ${LIGHT} 55%, ${rgba(PRIMARY, 0.08)} 100%), ${LIGHT}`
    : `radial-gradient(circle at 50% 18%, ${rgba(ACCENT, 0.18)} 0%, ${PRIMARY} 62%)`;
  const shadow = `0 18px 50px ${rgba(PRIMARY, light ? 0.18 : 0.5)}`;
  const logoCard = plan.brand.logo?.card ?? S.logoCard;

  return (
    <AbsoluteFill
      name="End card"
      style={{
        background: surface,
        backgroundColor: light ? LIGHT : PRIMARY,
        opacity: e,
        translate: `0px ${(1 - e) * 40 * u}px`,
        fontFamily: BODY,
        color: ink,
        display: "flex",
        flexDirection: kind === "wide" ? "row" : "column",
        alignItems: "center",
        justifyContent: "center",
        gap: kind === "wide" ? 0.06 * W : kind === "tall" ? 0.03 * H : 0.025 * H,
      }}
    >
      {kind === "wide" ? (
        <>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 36 * u }}>
            <LogoBox size={logoSize} card={logoCard} shadow={shadow} />
            {headBlock}
          </div>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 36 * u }}>
            {actionBox}
            {proofBlock}
          </div>
        </>
      ) : (
        <>
          <LogoBox size={logoSize} card={logoCard} shadow={shadow} />
          {headBlock}
          {actionBox}
          {proofBlock}
        </>
      )}
    </AbsoluteFill>
  );
};

// ============================================================ the ad
export const Ad: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const f = (s: number) => Math.round(s * fps);
  const fadeOut = plan.fadeOut ?? 0.4;
  const total = plan.meta.duration;
  return (
    <AbsoluteFill name="Ad" style={{ backgroundColor: PRIMARY }}>
      {plan.scenes.map((scene, i) => {
        const start = tt(scene.start);
        const end = Math.min(tt(scene.end), total);
        return (
          <Timed key={i} start={start} end={end}>
            <SceneInner enter={scene.enter ?? (i === 0 ? "none" : S.defaultEnter)}>
              <SceneView scene={scene} start={start} end={end} />
            </SceneInner>
          </Timed>
        );
      })}

      <LogoBug />
      <Chips />
      <Subtitles />

      {plan.endCard ? (
        <Timed start={endCardStart} end={total}>
          <EndCardView card={plan.endCard} />
        </Timed>
      ) : null}

      {plan.audio ? <Audio src={staticFile(plan.audio.src)} volume={plan.audio.volume ?? 1} /> : null}
      {fadeOut > 0 ? (
        <AbsoluteFill style={{ backgroundColor: PRIMARY, opacity: interpolate(frame, [f(total - fadeOut), f(total)], [0, 1], CLAMP) }} />
      ) : null}
    </AbsoluteFill>
  );
};
