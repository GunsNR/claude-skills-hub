# Engine routing: who builds the video

The agency layer (research, brand, brief, concepts, script, claims) is the same for every video. Only the **build** changes. Pick the engine after the brief exists, never before: the brief decides the engine, not the other way round.

Run `python scripts/detect_engines.py` (use `python3` on Mac/Linux) to see which engines this machine has. It checks skill folders and tools, and prints the ones you can use.

## Routing table (first match wins)

OneTake policy: **Remotion is the main engine.** A second engine doubles what has to be maintained, so HyperFrames workflows are optional extras. Use one only when it is already installed and clearly the better fit, and never install it without Izzy's yes.

| # | The job looks like… | Engine |
|---|---|---|
| 1 | You are **inside the OneTake studio** (detect_engines.py says so) | The studio's own Remotion compositions and its `ad-recut` skill. See `onetake-studio.md` |
| 2 | Izzy attached a **reference video** and said "make it like this" | `video-style-recreator`, then this skill does QA and delivery. The reference is study-only: never copy footage, script or a distinctive sequence |
| 3 | **Client footage** (product, job site, founder) | Studio `AdRecut`, or the built-in engine's `video` scenes. Overlays/captions only on talking-head footage: `talking-head-recut` / `embedded-captions` if installed |
| 4 | **3D product reveal** | `@remotion/three` inside the studio (needs the `angle` GL setting). Blender only with Izzy's approval. The built-in template has no 3D, so flag it |
| 5 | **Software/SaaS UI** walkthrough, and `product-launch-video` is already installed | That HyperFrames workflow (hand-off below). Otherwise use the built-in engine with screenshots as photo scenes |
| 6 | **Everything else**: a URL-only ad from site photos with voiceover, subtitles and an info end card | **Built-in Remotion engine** (`assets/remotion-template`). Always available, offline, free |

**Fallback rule.** If the matched engine is missing or its setup fails, build with the built-in Remotion engine. Say so in one line: *"product-launch-video isn't installed here, so I used the built-in engine."* Don't install anything on Izzy's machine without a yes.

**Never mix engines inside one video.** Finishing tools (the audio mix, the WhatsApp-safe encode, `qa_check.py`) can run on any engine's output.

## Hand-off to a HyperFrames workflow (row 5, optional)

HyperFrames workflows read a `BRIEF.md` at the project root. Write it first, and they skip their own interview (it is their "no-repeat token"). Steps:

1. `npx hyperframes init "videos/<brand>-<purpose>" --non-interactive --example=blank --skill=<workflow>`
2. Write `videos/<brand>-<purpose>/BRIEF.md` from the template below, filled from `work/brief.md`, `work/brand.md` and `work/claims.md`.
3. Copy the agency files into the project: `plan/brand.md`, `plan/claims.md`, `plan/script.md`, `plan/concepts.md`.
4. Load the workflow skill and follow it. Where it offers a choice, use the brief's answer.
5. When it renders, come back here for phases 9-11 (QA, clearance, delivery).

```markdown
---
workflow: product-launch-video
flow: automation
storyboard: no
message: "<single-minded message from brief.md>"
destination: <whatsapp | instagram-reels | tiktok | youtube | linkedin | website>
aspect: <1080x1836 | 1080x1920 | 1080x1350 | 1080x1080 | 1920x1080>
language: en
audience: "<audience line from brief.md>"
length: <NNs>
---

## Intent
<Two or three sentences: what this video is, for whom, the purpose and the tone in the brand's words.>

## Assets
- plan/brand.md — brand tokens: colours, fonts, logo treatment. Use these, not new ones.
- plan/claims.md — the ONLY allowed facts. No number, rating or promise outside it.
- plan/script.md — the approved voiceover. Use it verbatim.
- <path> — <each photo or logo, and where it belongs>

## Customizations
- End on a static <N>-second info card: logo, offer, phone, site.
- Word-synced captions; emphasis words: <list>.

## Notes
- One CTA: <exact CTA>. No invented urgency or superlatives.
- Music: <attached file | none: ask before generating>.
```

Set `storyboard: yes` only when Izzy asked to approve the storyboard first.

HyperFrames workflows can use paid voice and music providers once signed in. The **permission gates still apply**: use local engines unless Izzy approves spending.

## Plan-only mode (no shell)

Some surfaces can't run code, such as Claude desktop chat without a terminal. There, deliver the production packet instead:
- `brief.md`
- `concepts.md` (with the 3 hooks)
- `script.md`
- `storyboard.md`
- `claims.md`
- the engine choice

End with a one-line hand-off for a Claude Code session (desktop app Code tab, terminal or claude.ai/code):

> *"Build the video from this packet with brand-video-studio: <URL>, purpose <purpose>."*

Never pretend a render happened.
