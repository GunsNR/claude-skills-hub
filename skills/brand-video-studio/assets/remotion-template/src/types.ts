// Shape of src/plan.json — the single file the planning team writes.
// Every time value is a TimeRef: seconds, or a spoken word from captions.json.

export type TimeRef =
  | number
  | {
      word: number | string; // caption index, or the word itself (case/punctuation-insensitive)
      occurrence?: number; // 1 = first time the word is spoken (default)
      offset?: number; // seconds added after resolving
      edge?: "start" | "end"; // word start (default) or word end
    };

export type Enter = "none" | "fade" | "zoom" | "wipeUp" | "wipeLeft" | "slideUp" | "blur";

export type TextLine = {
  text: string;
  at?: TimeRef; // when the line animates in (defaults to scene start)
  accent?: boolean; // brand accent colour
  italic?: boolean;
};

export type Stat = {
  value: number; // counts up from 0
  prefix?: string;
  suffix?: string; // e.g. "+", "%", "k"
  decimals?: number;
  label: string; // e.g. "YEARS"
  at: TimeRef;
};

// tall = 10x17 / 9x16, square = 1x1 / 4x5, wide = 16x9
export type PanBy = { tall?: [number, number]; square?: [number, number]; wide?: [number, number] };

type SceneBase = { start: TimeRef; end: TimeRef; enter?: Enter };

export type PhotoScene = SceneBase & {
  type: "photo";
  src: string; // path inside public/, e.g. "img/kitchen.jpg"
  pan?: [number, number]; // 0..1 position along the image's overflow axis (start -> end)
  panBy?: PanBy; // per-layout override, e.g. keep a face in frame when a portrait photo is used in 16:9
  zoom?: [number, number]; // scale start -> end, e.g. [1, 1.08]
  stat?: Stat;
};

export type VideoScene = SceneBase & {
  type: "video";
  src: string; // path inside public/, e.g. "clips/install.mp4"
  trimStart?: number; // seconds skipped at the start of the clip
  playbackRate?: number;
  stat?: Stat;
};

export type KineticScene = SceneBase & {
  type: "kinetic";
  background?: "primary" | "accent" | "light";
  eyebrow?: TextLine;
  lines: TextLine[];
  footer?: TextLine;
};

export type CtaScene = SceneBase & {
  type: "cta";
  src?: string; // optional photo behind the headline
  pan?: [number, number];
  panBy?: PanBy;
  zoom?: [number, number];
  label?: TextLine;
  lines: TextLine[];
};

export type Scene = PhotoScene | VideoScene | KineticScene | CtaScene;

export type Chip = { text: string; at: TimeRef; until: TimeRef; slot?: number };

export type EndCard = {
  start: TimeRef; // holds until the end of the video
  theme?: "light" | "dark"; // default comes from the style
  eyebrow?: string;
  headline: string[]; // 1-2 short lines
  sub?: string;
  action?: { label: string; primary: string; lines?: string[] }; // e.g. CALL TODAY / phone / site / email
  checklist?: string[]; // max 3, each a sourced claim
  rating?: string; // e.g. "5.0 on Google" — only if sourced
  footer?: string; // service area, address, hours…
};

export type FontRole = { family: string; weights?: string[] };

export type Plan = {
  version: number;
  meta: {
    title: string;
    purpose: string;
    style: StyleId;
    fps: number;
    duration: number; // seconds, including the end-card hold and fade
    formats: FormatId[];
  };
  brand: {
    name: string;
    colors: {
      primary: string; // darkest brand colour (backgrounds, ink)
      accent: string; // highlight colour (chips, emphasis, CTA)
      light: string; // light surface (end card)
      accentDark?: string; // accent that is readable on the light surface
      text?: string; // text on dark, default white
    };
    fonts: { display: FontRole; body: FontRole };
    logo?: { src: string; card?: "white" | "dark" | "none" };
  };
  audio?: { src: string; volume?: number };
  captions?: { show?: boolean; emphasis?: string[] };
  logoBug?: { show?: boolean };
  scenes: Scene[];
  chips?: Chip[];
  endCard?: EndCard;
  fadeOut?: number; // seconds of fade to black-ish at the very end
};

export type StyleId =
  | "luxury-editorial"
  | "local-pro"
  | "bold-kinetic"
  | "clean-tech"
  | "warm-lifestyle"
  | "social-native";

export type FormatId = "10x17" | "9x16" | "4x5" | "1x1" | "16x9";

export const FORMATS: Record<FormatId, [number, number]> = {
  "10x17": [1080, 1836], // WhatsApp status / chat, fills most phones without crop
  "9x16": [1080, 1920], // Reels, TikTok, Shorts, Stories
  "4x5": [1080, 1350], // Instagram / Facebook feed
  "1x1": [1080, 1080], // square feed
  "16x9": [1920, 1080], // YouTube, website, TV
};
