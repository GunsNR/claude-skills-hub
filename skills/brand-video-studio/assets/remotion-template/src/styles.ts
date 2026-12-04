import { Easing } from "remotion";
import type { StyleId } from "./types";

// A style is the "art direction" layer. Brand colours and fonts come from plan.json;
// the style decides how they move, how captions behave and how loud the design is.
// See references/style-library.md for when to pick each one.

export type Style = {
  id: StyleId;
  ease: (t: number) => number; // entrances
  soft: (t: number) => number; // pans, wipes
  enterSeconds: number; // scene transition length
  defaultEnter: "fade" | "zoom" | "wipeUp" | "wipeLeft" | "slideUp" | "blur";
  scrim: number; // 0..1 darkness behind captions/tags
  headline: { font: "display" | "body"; weight: number; upper: boolean; tracking: number; scale: number };
  caption: {
    font: "display" | "body";
    weight: number;
    size: number; // px at 1080 wide
    upper: boolean;
    emphasis: "display-italic" | "accent" | "accent-box"; // how emphasis words look
    active: "accent" | "box" | "scale"; // how the word being spoken looks
    emWeight: number; // weight of display-italic emphasis (must exist as an italic file, e.g. "600i")
    dimUnspoken: boolean;
    stroke: boolean; // social-native style outline
  };
  chip: "outline-pill" | "solid-block" | "glass-card" | "check-tag";
  endCard: "light" | "dark";
  logoCard: "white" | "dark" | "none";
};

const B = Easing.bezier;

export const STYLES: Record<StyleId, Style> = {
  // Premium services & products: interiors, real estate, med-spa, jewellery, law, hospitality.
  "luxury-editorial": {
    id: "luxury-editorial",
    ease: B(0.16, 1, 0.3, 1),
    soft: B(0.45, 0, 0.2, 1),
    enterSeconds: 0.4,
    defaultEnter: "fade",
    scrim: 0.9,
    headline: { font: "display", weight: 700, upper: false, tracking: 0, scale: 1 },
    caption: { font: "body", weight: 700, size: 70, upper: false, emphasis: "display-italic", active: "accent", emWeight: 600, dimUnspoken: true, stroke: false },
    chip: "outline-pill",
    endCard: "light",
    logoCard: "white",
  },
  // Trades & local services: HVAC, roofing, plumbing, cleaning, dental, auto, movers.
  "local-pro": {
    id: "local-pro",
    ease: B(0.2, 0.9, 0.25, 1),
    soft: B(0.4, 0, 0.2, 1),
    enterSeconds: 0.3,
    defaultEnter: "wipeLeft",
    scrim: 0.85,
    headline: { font: "display", weight: 800, upper: true, tracking: 1, scale: 1.05 },
    caption: { font: "body", weight: 800, size: 68, upper: true, emphasis: "accent", active: "accent", emWeight: 800, dimUnspoken: true, stroke: false },
    chip: "check-tag",
    endCard: "dark",
    logoCard: "white",
  },
  // Promos, sales, events, fitness, launches: loud, fast, high contrast.
  "bold-kinetic": {
    id: "bold-kinetic",
    ease: B(0.05, 0.9, 0.1, 1),
    soft: B(0.6, 0, 0.3, 1),
    enterSeconds: 0.22,
    defaultEnter: "zoom",
    scrim: 0.8,
    headline: { font: "display", weight: 400, upper: true, tracking: 1, scale: 1.25 },
    caption: { font: "display", weight: 400, size: 84, upper: true, emphasis: "accent-box", active: "box", emWeight: 400, dimUnspoken: false, stroke: false },
    chip: "solid-block",
    endCard: "dark",
    logoCard: "white",
  },
  // SaaS, apps, agencies, fintech, B2B: clean, glassy, calm confidence.
  "clean-tech": {
    id: "clean-tech",
    ease: B(0.22, 1, 0.36, 1),
    soft: B(0.45, 0, 0.25, 1),
    enterSeconds: 0.35,
    defaultEnter: "slideUp",
    scrim: 0.75,
    headline: { font: "display", weight: 800, upper: false, tracking: -1, scale: 0.95 },
    caption: { font: "body", weight: 700, size: 64, upper: false, emphasis: "accent", active: "accent", emWeight: 700, dimUnspoken: true, stroke: false },
    chip: "glass-card",
    endCard: "dark",
    logoCard: "none",
  },
  // Restaurants, cafés, boutiques, wellness, family & community services: warm and human.
  "warm-lifestyle": {
    id: "warm-lifestyle",
    ease: B(0.25, 1, 0.5, 1),
    soft: B(0.45, 0, 0.3, 1),
    enterSeconds: 0.45,
    defaultEnter: "blur",
    scrim: 0.8,
    headline: { font: "display", weight: 400, upper: false, tracking: 0, scale: 1.05 },
    caption: { font: "body", weight: 700, size: 68, upper: false, emphasis: "display-italic", active: "accent", emWeight: 400, dimUnspoken: true, stroke: false },
    chip: "outline-pill",
    endCard: "light",
    logoCard: "white",
  },
  // Organic social / UGC feel: TikTok-style captions, quick jump zooms, light branding.
  "social-native": {
    id: "social-native",
    ease: B(0.1, 0.9, 0.2, 1),
    soft: B(0.5, 0, 0.3, 1),
    enterSeconds: 0.18,
    defaultEnter: "zoom",
    scrim: 0.55,
    headline: { font: "body", weight: 900, upper: false, tracking: 0, scale: 1 },
    caption: { font: "body", weight: 800, size: 72, upper: false, emphasis: "accent", active: "box", emWeight: 800, dimUnspoken: false, stroke: true },
    chip: "solid-block",
    endCard: "dark",
    logoCard: "white",
  },
};
