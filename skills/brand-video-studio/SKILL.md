---
name: brand-video-studio
description: "Izzy's OneTake Video Ads agency in a box and front door to the video system. Paste any company's website URL and it runs a top-tier agency process: research, claims ledger, Brand DNA, creative brief, 3 scored creative routes, 3 hooks, script, storyboard, style frames, casting and asset-rights checks, brand/legal QA and a tracking link per version. It builds with Remotion: inside the OneTake studio it uses the studio's own compositions and ad-recut skill; anywhere else it uses its built-in free engine (natural voiceover, word-synced subtitles, brand-matched style, info end card; 9:16 default, plus 10:17 WhatsApp, 4:5, 1:1, 16:9). Use whenever Izzy asks to create, make or produce a video, ad, commercial, promo, reel, short, story or launch video for a website, URL, company, brand or client (e.g. 'create a video for example.com', 'OneTake video for acme.com'), even without the words brand or style. If the purpose is missing, ask only that."
---

# brand-video-studio

Website URL in, finished on-brand ad video out, for any company. This is the production system for **OneTake Video Ads**, Izzy's video-ad business. Claude runs the team of a top-tier video ad agency, one role at a time. Each role writes one short file, and then Remotion builds the video:
- inside the OneTake studio (on Izzy's PC), with the studio's own compositions;
- anywhere else, with this skill's built-in engine.

The same agency process and OneTake rules apply either way.

```
URL ─► AGENCY LAYER (always) ─► ENGINE ROUTER ─► BUILD ─► FINISHING + QA + DELIVERY (always)
       research · brand · brief     engine-routing.md    OneTake studio        audio · encode · qa_check
       concepts · hooks · script                         or built-in Remotion  casting · rights · tracking
```

The built-in engine has been tested end to end. It produced Izzy's approved Rockland Window Covering ad (Nov 2026). It is free: local voice, local captions and local upscaling, with no paid APIs.

## Quick start
Izzy types **"Create a video for example.com"**. A purpose, platform, offer, photos, flyer, music or reference video are optional.
1. If the purpose is missing, ask the one purpose question below. Nothing else.
2. Run phases 0-11. Each has a "Done when".
3. Deliver the video and `delivery.md` in Izzy's output format.

## Intake: ask one question at most
Read the request for:
- the URL;
- the purpose and platform;
- length and offer;
- deliverable tier ("campaign", "ad pack", "all sizes");
- attachments: photos, logo, flyer or PDF, music, footage, a reference video;
- a voice preference.

What to ask:
- **No URL:** ask for it. This is the only other question allowed.
- **No purpose:** ask exactly once, as options (use AskUserQuestion if available): *"What should this video do?"*
  1. Get leads and calls
  2. Promote an offer or sale
  3. Build awareness
  4. Launch something new
  5. Build trust (reviews)
  6. Recruit or hire
  7. Organic social post
  8. Explain how it works
- **Everything else defaults.** List the defaults as labeled assumptions in the delivery:

| Item | Default |
|---|---|
| Format | 9:16 (1080x1920): Reels, TikTok, Shorts, WhatsApp Status, and the studio's format. Use 10:17 (1080x1836) when Izzy says WhatsApp chat or 10:17. Add others only if asked (each extra format is an add-on on paid orders) |
| Tier | Single master. Social set or Ad test pack only when asked or for paid ads (team-playbook §0) |
| Length | Set by the purpose (`purposes.md`). Lead-gen: about 21 s story + 5 s end card |
| Voice | Male. In the studio: MiniMax `English_Trustworth_Man` at 1.05 (about 2-3¢ per ad; say the price first). Elsewhere: free local `am_michael` at 1.0, mixed at Izzy's approved level (voice x0.65) |
| Music | Izzy's attached or licensed track. Otherwise voice-only, and offer music at delivery |
| End card | Static 5-second info hold: logo, offer, phone, site, up to 3 proof points, service area |
| Captions | On, word-synced, with brand emphasis words |

## The agency team
| # | Role | Writes (in `work/`) | Read first |
|---|---|---|---|
| 0 | Account lead / producer | `job.md`: job ticket, deliverables, mode | team-playbook §0 |
| 1 | Research & insights | `research.md`, `claims.md` | team-playbook §1 |
| 2 | Brand strategist | `brand.md` (Brand DNA) | team-playbook §2 |
| 3 | Strategy planner | `brief.md`: one message, proof, CTA, KPI | team-playbook §3, purposes.md |
| 4 | Creative director | `concepts.md`: 3 routes scored → 1, plus 3 hooks | team-playbook §4, style-library.md |
| 5 | Copywriter | `script.json` (or `script.md` for HyperFrames) | script-rules.md |
| 6 | Director / editor | `storyboard.md`, then the engine build | team-playbook §6, engine-routing.md |
| 7 | Art director | style-frame review (stills) | team-playbook §7 |
| 8 | QA, brand & legal | casting check, asset register, QA and clearance checklist | team-playbook §8, onetake-studio.md |
| 9 | Performance lead | tracking links, test plan, learning log | team-playbook §9 |
| 10 | Producer | `delivery.md` and the hand-over | team-playbook §10 |

Read only the reference for the phase you are in. Each one is short.

## Procedure
0. **Job ticket and surface check (Account lead).**
   - Run `python scripts/detect_engines.py` (`python3` on Mac/Linux). It reports one of three modes:
     - **STUDIO:** you're inside the OneTake studio. Read `references/onetake-studio.md` and the studio's `ad-recut` skill now, and record each phase in the studio's 8 steps.
     - **FULL PRODUCTION:** the built-in engine.
     - **PLAN-ONLY:** no tools to render.
   - Write `work/job.md`.
   - In plan-only mode (no shell, e.g. desktop chat), do phases 1-6 as documents only. Then hand off (`engine-routing.md` § Plan-only).
   - Done when: job.md names the purpose, tier, mode and planned engine.
1. **Research (Research & insights).**
   - Scrape the homepage with Firecrawl `firecrawl_scrape`, `formats: ["branding","images","links","markdown"]`. Then scrape up to 4 key pages (services, about, contact, reviews/gallery). Run the scrapes in parallel.
   - Download the 6-12 best images and the logo to `work/assets/`.
   - Log every usable fact in `work/claims.md` with its exact quote and source URL.
   - Read `video-learnings.md` in the projects folder if it exists.
   - Done when: the ledger has contact details, the offer, 3+ proof points and 4+ usable visuals, or lists what is missing.
2. **Brand DNA (Brand strategist).** Turn the scrape into video tokens:
   - primary (darkest ink);
   - accent (brand hue, lifted to read on primary);
   - light surface;
   - accentDark;
   - display and body fonts;
   - logo treatment;
   - tone;
   - archetype.

   Done when: `work/brand.md` is filled in from the template.
3. **Creative brief (Strategy planner).** One page:
   - objective and KPI;
   - audience want and worry;
   - single-minded message;
   - reasons to believe (ledger rows only);
   - offer and one CTA;
   - mandatories;
   - format and length;
   - tracking method.

   Done when: `work/brief.md` exists.
4. **Concepts (Creative director).**
   - Write 3 routes. Score them on ABCD (Attention, Branding, Connection, Direction) and pick the winner.
   - Write 3 hooks.
   - Pick the style from `style-library.md`.
   - Choose the engine with `engine-routing.md`: brief first, engine second. Update job.md.

   Done when: `work/concepts.md` has the scores, the winner, the alternative, 3 hooks, the style and the engine.
5. **Script (Copywriter).**
   - Write the voiceover in the purpose's beat structure, inside the word budget (about 2.4 words/sec).
   - Follow the text-to-speech rules and add `|` subtitle breaks. Hook 1 opens it.
   - Every claim must be a ledger row.

   Done when: the script is valid and fits the length.
6. **Build (Director / editor plus engine).**
   - **Built-in engine:** follow `production-pipeline.md`:
     1. voiceover;
     2. align;
     3. storyboard (`work/storyboard.md`);
     4. `src/plan.json`, with animations anchored to spoken words;
     5. fonts;
     6. images;
     7. mix.
   - **HyperFrames engine:** write the hand-off `BRIEF.md` (`engine-routing.md`) and run that workflow with the approved script and brand tokens.

   Done when: the project builds (`npx tsc --noEmit` passes, or the workflow's own gate passes).
7. **Style frames (Art director).** Look at 5-6 stills: hook, proof, CTA, end card. Fix text over faces, low contrast, overlaps, crops and anything that looks like a template. Done when: the contact sheet would pass a client review.
8. **Render.**
   - Render the tier's deliverables, named per team-playbook §10.
   - Hook variants and cutdowns are copies of the project with one change each.

   Done when: every MP4 exists in `out/`.
9. **QA and clearance.**
   - **Before the final render (phase 8):** every asset must pass the OneTake casting check and have a production-asset register row (`onetake-studio.md` § House rules).
   - **After rendering:** run `qa_check.py` on every MP4; it must print ALL CLEAR. Then run the brand, legal and accessibility checklist (team-playbook §8).
   - **Paid orders:** nothing goes to the client until Izzy releases it.

   Done when: every box is ticked, or the item is cut or flagged.
10. **Measure (Performance lead).**
    - Write the exact UTM or click-to-chat link.
    - Write the test plan (Ad test pack only).
    - Append a line to `video-learnings.md`.

    Done when: the links are paste-ready.
11. **Deliver (Producer).** Send the MP4(s) (SendUserFile, or the paths) and `work/delivery.md`, using the output template below. Done when: Izzy has the files, and any open facts are listed as tasks.

## Decision rules
- **Source priority for facts:**
  1. Izzy's attachments and words;
  2. the site's contact/about pages;
  3. the rest of the site;
  4. the Google Business Profile.

  On a conflict, use the highest source, show it, and flag it as Next task #1.
- **Stop and ask** (beyond the purpose) only when there are no usable visuals at all, or when the end-card offer or phone is contradictory and the sources don't settle it. Otherwise proceed and label assumptions.
- **Images:** prefer real project photos over stock. Never use a competitor's photos. If a person's face is the hero, flag it.
- **Downloads blocked:** try a fetch tool, then a Firecrawl screenshot, then ask Izzy for 4-8 photos. Never invent visuals.
- **Fewer than 4 images:** use more kinetic-type scenes and stat badges, not repeated photos.
- **Music:** never pull it from the web. AI music, voice or image generators spend credits, so ask first.
- **No unverifiable superlatives** ("best", "#1"). Quote ratings and review counts exactly, from a visible source.
- **One CTA.** Show it, say it and repeat it on the end card.

## Output template (Izzy's format)
**Decision / Recommendation:** the file(s), plus one line on the concept.
**Why** (3 bullets): the winning route and why; the style and brand fit; the proof used.
**Next 1-3 tasks** with Definition of Done. Always include: confirm any flagged facts, test-play in WhatsApp or the target app, start tracking with the given link.
**Risks + mitigations.**
**Assumptions** (the defaults used) · **Files** (MP4 paths, project folder, delivery.md) · **Offer next** (the alternative route and hooks 2-3).

## OneTake house rules (always)
Full text in `references/onetake-studio.md`. In short:
- **Casting check** on every asset before render.
- **Asset-rights register;** references are never shipped.
- **Starter scope:** $150 for one 15-30 s ad, one concept, one aspect ratio, captions, one revision.
- **A tracked link per version.**
- **No invented evidence.**
- **Keep Rank Logic separate.**

## Permission gates
Ask and wait for a clear yes before any of these:
- spending money or credits: AI image, video, music or voice generators (including MiniMax and Lyria through treg; say the price first), and paid HyperFrames providers;
- posting or publishing anywhere;
- emailing or sending the video to anyone else;
- installing skills or tools on Izzy's own computer;
- using footage that didn't come from Izzy or the client's own site;
- deleting project files.

Scraping the public website Izzy named and rendering locally need no extra approval. That is the job.

## Common mistakes
- Writing the script before the claims ledger exists. That is how invented facts happen.
- Picking the engine before the brief. The brief decides; the engine builds.
- Presenting one idea. Always score 3 routes, and keep the runner-up to offer.
- Timing animations by guesswork. Anchor them to spoken words (`word_index.txt`).
- Rendering before looking at the stills.
- Sending Remotion's raw MP4 (yuvj420p) to WhatsApp. Always use `render.py`'s encode.
- Shipping without a tracking link. A video nobody can measure can't be improved.

## Files in this skill
- `references/team-playbook.md`: each role's checklist and templates (job ticket, claims, Brand DNA, brief, concepts, storyboard, style frames, clearance, measurement, delivery).
- `references/onetake-studio.md`: OneTake studio mode, its 8-step mapping, voice/music/master settings, and the house rules (casting, rights, package, attribution).
- `references/engine-routing.md`: which engine builds what (Remotion first), the optional HyperFrames hand-off, fallback and plan-only mode.
- `references/style-library.md`: 6 styles plus the selection matrix.
- `references/purposes.md`: the beat structure, length and CTA for each purpose; the hook menu.
- `references/script-rules.md`: voiceover writing for natural text-to-speech; the voice list.
- `references/platform-specs.md`: formats, safe zones, encode and loudness targets.
- `references/production-pipeline.md`: built-in engine commands, the plan.json reference, troubleshooting.
- `references/example-plan.json` and `example-script.json`: the approved Rockland ad as a worked example.
- `scripts/`: detect_engines, setup, new_project, fetch_fonts, prep_images, voiceover, align_captions, mix_audio, render, qa_check, sr_convert.
- `assets/remotion-template/`: the built-in data-driven engine (edit only `src/plan.json`; it adapts to every format).
