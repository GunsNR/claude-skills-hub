# OneTake studio mode

OneTake Video Ads is Izzy's video-ad business. Its studio is a local app on Izzy's PC: Next.js and Remotion, an 8-step project flow, and an `ad-recut` project skill. It was built from the brief on `GunsNR/claude-skills-hub`, branch `claude/zen-tesla-u1i0f5` (`video-ad-studio/OPUS_IMPLEMENTATION_PROMPT.md`).

It lives only on Izzy's PC. Its exact folders are in Izzy's local notes, not in this public repo. If you are not inside it, ask Izzy to open Claude Code in the studio folder.

## When studio mode applies
Use it when the working folder (or a parent) has any of these:
- `.claude/skills/ad-recut/SKILL.md`
- `remotion/recut/AdRecut.tsx`
- `src/lib/workflow.ts`

`scripts/detect_engines.py` reports it. In studio mode, **the studio's own files are the source of truth**. Read `.claude/skills/ad-recut/SKILL.md` and the project instructions before building. Where they disagree with this skill, the studio wins on *how to build*, and this skill wins on *planning, facts and clearance*.

Outside the studio (a cloud session, another folder), use the bundled engine and apply the same OneTake rules below.

## Map the agency phases onto the studio's 8 steps
Record each step in the studio, not only in chat. A recent client recut (Dec 2026) was done by hand in chat and skipped Review, Deliver and Wrap. Don't repeat that.

| Studio step | Agency phase (this skill) | What goes in |
|---|---|---|
| Brief | 0-3: job ticket, research, Brand DNA, brief | audience, offer, one action, format; claims ledger rows |
| Script | 4-5: concepts, hooks, script | winning route, hook 1, VO lines; hooks 2-3 noted |
| Look & references | 2 + 4: brand tokens, style | colours, fonts, logo; references go in the **reference register** (study only, never shipped) |
| Files & rights | 1 + 8: assets, clearance | every asset in the **production-asset register** with its casting check |
| Render | 6-8: build, style frames, render | the studio's compositions and render worker |
| Review | 8-9: QA and clearance | the checklist (team-playbook §8) and `qa_check.py` |
| Deliver | 10-11: tracking, delivery pack | files, tracked link per version, delivery message draft (never sent automatically) |
| Wrap | 9: learning log | costs (estimated vs actual), time spent, result pending |

## Build inside the studio
- **Client footage supplied:** build with the studio's `AdRecut` composition, following the `ad-recut` skill:
  - a props builder writes `props.json`;
  - VO chunks become clip plan, overlays, SFX and end card;
  - alternatives are separate props files (e.g. `props-rates.json`).
- **No footage (URL only):**
  - use the studio's own template compositions if it has them (look in `remotion/`);
  - otherwise build with this skill's bundled engine, inside the studio's `public/uploads/<client>/` folder, so the job stays in one place.
- **Scene library:**
  - the overlay styles seen in the `ad-recut` skill include hook, label, slam, card, search, define, word, globe, vet, stat, flow, strike and scroll;
  - map beats to them: a definition hook → `define`; services → `word`/`scroll`; differentiators → `strike`/`flow`/`vet`/`stat`;
  - these are tools, not a house look. Pick per brand and route.
- **Client logo intro** (`intro {logo, seconds}`) and the **Onetake badge** for the last 5 s are the studio's standard finish. Keep the badge small and corner-placed, and never over the CTA.

## Voice, music and mastering in the studio
- **Voice:**
  - The studio's voice is MiniMax `speech-2.8-hd`, voice `English_Trustworth_Man`, speed 1.05, through the treg tool registry.
  - It costs about $0.0001 per character, so a 45-word script is about 2-3¢.
  - Standing rule: **tell Izzy the price before any treg call over 1¢**, and wait for a yes.
  - The free fallback is Kokoro `am_michael` (bundled).
- **Matching a new line to an existing voiceover:** raw MiniMax output is about −27 LUFS.
  1. Measure the same phrase in both files (ebur128) and apply the gain difference.
  2. Splice only in silences (silencedetect −30 dB, 70 ms).
- **Music:**
  - Lyria-generated tracks (paid; ask first), Izzy's own, or properly licensed tracks.
  - Land the drop on the end-card logo reveal.
  - Mixkit's free licence covers online ads, not TV or radio. Record it in the asset register.
- **Master:** `loudnorm=I=-14:TP=-1.5:LRA=7`, AAC 192k. Then run the WhatsApp-safe video encode (`render.py`, or the same ffmpeg settings), because Remotion outputs full-range `yuvj420p`.

## OneTake house rules (apply in every mode)
1. **Casting check (gate before render).** Izzy's standing default for OneTake:
   - no live-action women;
   - prefer products, buildings, equipment, environments, and male presenters or workers;
   - animated women only with modest, family-friendly presentation.

   Check background footage and crowds too, and record the check per asset in the register. A client's brief changes this only with Izzy's approval. Flag the shot; don't silently drop client footage.
2. **Asset rights (gate before render).** Every shipped asset gets a production-asset register row:

   `file | origin | licence | credit needed | allowed use (web/social/ads/TV) | casting check | OK`

   - Client-supplied or site assets: origin = the client.
   - Pexels: no implied endorsement by identifiable people or brands.
   - Never ship anything from the reference register.
3. **Package scope.** Starter ($150) is:
   - one 15-30 s ad;
   - one concept and one aspect ratio;
   - burned-in captions;
   - licensed assets;
   - one revision round.

   Extra formats, hook variants, rush and broadcast use are add-ons; prices are in the studio's pricing config. A tier above "Single" (team-playbook §0) on a paid order is an add-on, so confirm it first.
4. **One revision included.** A second revision needs the paid add-on recorded first.
5. **No delivery to the client** until the QA checklist is complete and Izzy releases it. Messages to clients are drafts, never sent automatically.
6. **Attribution.** Each version gets its own tracked link. Studio KPIs per version:
   - inquiries;
   - qualified inquiries;
   - paid orders;
   - cost to get a customer;
   - contribution margin.
7. **No invented evidence.** No testimonials, results or numbers that aren't real and sourced. Label fictional demos as fictional.
8. **Keep businesses separate.** Never reuse Rank Logic (SEO agency) branding, data or clients in OneTake work.
