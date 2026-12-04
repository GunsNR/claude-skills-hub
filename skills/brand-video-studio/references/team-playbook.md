# Team playbook

This is how a top-tier ad agency plans a video, run by Claude one role at a time. Each role is a checklist plus a template. Fill in the template in `work/`, then move on. Keep each file short, because every line should change the video.

**House principles:**
- **One message.**
- **Facts only from the claims ledger.**
- **Brand inside 5 seconds.**
- **Designed for sound-off, rewarded with sound-on.**
- **Every video ships with a way to measure it.**

## Contents
0. Account lead / producer: job.md (job ticket and deliverables)
1. Researcher: research.md + claims.md
2. Brand strategist: brand.md (Brand DNA)
3. Strategist: brief.md
4. Creative director: concepts.md (3 routes → 1, plus 3 hooks)
5. Copywriter: see script-rules.md
6. Director / editor: storyboard.md, then the engine build
7. Art director: style frames (stills review)
8. QA, brand and legal clearance
9. Performance lead: measurement, test plan, learning log
10. Delivery pack: delivery.md

---

## 0. Account lead / producer: job.md

Write this first, in under 15 lines. It is the contract for the run.

```
Client / URL:        <name> — <url>
Purpose:             <from purposes.md>     Asked by Izzy: yes/no (default used?)
Deliverables:        <master format + length>  (+ pack items below if ordered)
Engine (planned):    <from engine-routing.md; confirmed after the brief>
Mode:                full production | plan-only (no shell)
Inputs from Izzy:    <attachments, offer, music, voice preference>
Open questions:      <none, or the one purpose question>
Approval gates hit:  <none | spending | publishing | …>
Due:                 this session
```

**Deliverables tiers.** Default to Single. Go up a tier only when Izzy asks ("campaign", "ad pack", "A/B", "all sizes") or says it is for paid ads. On a paid OneTake order, anything above Single is an add-on: confirm it is sold first.

| Tier | What ships |
|---|---|
| **Single** (default; = OneTake Starter) | 1 master in the requested format (9:16 if none) |
| **Social set** | the master in 9:16 + 10:17 + 1:1 (+ 16:9 if YouTube or a website is named) |
| **Ad test pack** | Social set + 2 hook variants of the master (3 hooks in total) + a 15 s cutdown |

**Hook variants.** Copy the project folder (skip `node_modules` and `out`), change only the first script line and the scenes it covers, then rerun phases 6-9. **Cutdown.** Same method: keep the hook, the best proof beat and the CTA.

---

## 1. Researcher

**Scrape order:**
1. Homepage: Firecrawl `formats: ["branding","images","links","markdown"]`.
2. Pick up to 4 pages from `links`: services/products, about, contact, reviews/testimonials/gallery.
3. If the site shows a Google rating widget, record it exactly as shown, with the page URL.
4. Izzy's attachments (flyer PDF, photos) count as sources, and they outrank the site.

**Asset hunt.** You want 6-12 images. Use `images` from the scrape plus `branding.images.logo` and `ogImage`.

1. Download each one to `work/assets/` with `curl -fL -o`.
2. If a download is refused, try once more through any available fetch tool. If that fails too, use a Firecrawl `screenshot` of the page (it can be cropped). As a last resort, ask Izzy for uploads.
3. Rank the images:
   - real project or product photos;
   - team or location photos;
   - product close-ups;
   - lifestyle images;
   - icons and graphics, which are never hero shots.
4. Reject:
   - images under 500 px on the short side (unless they are the only ones);
   - images with baked-in text (except a flyer used as a whole);
   - another brand's ad creative;
   - obvious stock-photo watermarks.

**claims.md template** (the only allowed source of on-screen and spoken facts):

| # | Claim (as it will appear) | Exact quote from source | Source (URL or file) | Use? |
|---|---|---|---|---|
| 1 | 35+ years of experience | "over 35 years of experience" | https://…/about | ✓ |
| 2 | Free in-home estimate | "Free In-Home Estimate" | https://…/#estimate | ✓ |
| 3 | 555-201-4400 | "Call 555-201-4400" | flyer PDF, page 1 | ✓ (site shows a different number: FLAG) |

Rules:
- Paraphrasing is fine, but the meaning must not grow. "Over 35 years" can become "35+ years"; it can never become "40 years".
- Mark conflicts with FLAG.

**Two registers (OneTake rule):**
- **Reference register:** competitor ads and inspiration you study. Never shipped.
- **Production-asset register:** everything that goes in the video (`work/assets-register.md`).

Site images count as client-supplied. Note the page they came from.

**research.md:**
- 5-line business summary;
- services list;
- service area;
- audience clues;
- competitors named on the site (to avoid, never copy);
- the asset list with ranks.

---

## 2. Brand strategist: brand.md (Brand DNA)

```
Name on screen:            (exact, e.g. "Rockland Window Covering")
Short name / logo text:    (e.g. "RWC")
Archetype:                 (Craftsman-Premium | Trusted-Local-Pro | Bold-Challenger | Modern-Innovator | Warm-Caretaker | Friendly-Everyday)
Tone (3 words):            (e.g. refined, calm, expert)
Video colour tokens:
  primary     #______  darkest brand ink: backgrounds, scrims (near-black/navy/forest)
  accent      #______  brand hue, lifted to >= 4.5:1 contrast on primary (used for tags, emphasis, CTA)
  light       #______  light surface for a light end card (cream/off-white/brand tint)
  accentDark  #______  accent that reads on `light` (often the site's original brand hue)
Fonts:  display ______ (headlines)   body ______ (subtitles, tags)
Logo:   file ______  shape (square / wide wordmark)  background (transparent / white / dark)  card: white|dark|none
Visual world: what the photos show; what to emphasise; what to avoid
Words the brand uses: (3-6 phrases worth echoing in VO)
```

**Colour rules:**
- Site palettes are often mid-tones. For video, `primary` must be dark enough that white subtitles read on it. The Rockland site gold is #8E6D13. That is accentDark; the lifted #F2C14E is the accent.
- Check contrast. Accent on primary ≥ 4.5:1; accentDark on light ≥ 4.5:1. If either fails, adjust lightness and keep the hue.

**Font rules:**
- Use the site's fonts if they are Google Fonts (Firecrawl `branding.fonts`).
- If they are system fonts (Georgia, Helvetica), use the style-library default for the chosen style.
- Never more than 2 families.

**Logo rules:**
- A logo with transparency or dark lettering goes on a white card (`card: "white"`).
- A white logo uses `card: "dark"` or `"none"`.
- A wide wordmark is handled automatically.

---

## 3. Strategist: brief.md

```
Purpose:            (from purposes.md: lead-gen | offer | awareness | launch | trust | recruit | social | explainer)
Objective:          one measurable action (e.g. "calls for a free in-home estimate")
Audience:           who, where, what they want, what worries them (from site/reviews; label guesses)
Single-minded message: ONE sentence the viewer should remember
Reasons to believe: 2-4 claim numbers from claims.md
Offer + CTA:        exact offer wording + exact action (call / WhatsApp / visit / book)
Mandatories:        logo, phone, site, licence numbers, disclaimers
Format / length:    9:16, 27 s (21.6 s story + 5 s end card hold + 0.4 s fade)
Tracking (ROI):     how Izzy will know it worked — pick one: UTM link on the site URL
                    (?utm_source=whatsapp&utm_medium=video&utm_campaign=<name>), a call-tracking
                    number, a "mention this video" code, or WhatsApp click-to-chat link. Never invent results.
Style + concept:    (filled by the creative director)
```

---

## 4. Creative director: concepts.md

Agencies never present one idea. Write **3 creative routes**, score them and pick one. All three must be buildable from the assets you actually have.

```
Route A — <name>: <one-sentence concept>. Style: <style id>. Hook: "<first line>"
Route B — …
Route C — …
```

**Score each route 1-5 on four things.** This is the ABCD check, after Google's YouTube creative guidance.

| | What it asks |
|---|---|
| **Attention** | Does the first 1.5 s stop the scroll (strongest image, motion, words on screen by 1 s)? |
| **Branding** | Is the brand seen or heard within 5 s, and then again at the end? |
| **Connection** | Does it speak to the audience's real want or worry from brief.md, with proof? |
| **Direction** | Is there one clear CTA, shown and said? |

Then:
1. **Pick the route with the highest total.** On a tie, choose the one closest to the brand archetype. Write one line on why it won, and keep the runner-up as "Alternative" for Izzy to request later.
2. **Write 3 hooks** for the winning route (first spoken line plus first on-screen text). Use different hook types from `purposes.md`: transformation, question, bold number, callout, offer-first, pain. The master uses hook 1; hooks 2-3 feed the Ad test pack or a later A/B test.
3. **Set the motion vocabulary** from the style: entrance types, pace (average shot length) and 6-10 subtitle emphasis words (brand name, key benefit, numbers, offer).

Example concept: *"A slow walk through finished rooms where every tag names the craft, ending on an elegant free-estimate card."*

---

## 6. Director / editor: storyboard.md, then plan.json

This section is for the built-in engine. HyperFrames engines write their own `STORYBOARD.md` from the hand-off brief (`engine-routing.md`); the editing rules below still apply to them.

Run the voiceover and alignment first so real timings exist. Then write:

| # | Time (s) | Visual (asset / scene type) | On-screen text (tags, headline, stat) | Motion / entrance | VO (words) | Beat |
|---|---|---|---|---|---|---|
| 1 | 0.0-4.3 | dining.jpg photo, pan right | tag "Custom Window Treatments" | none (hard open), slow pan | "The right window treatment…" | Hook |

**Editing rules:**
- **The first 1.5 s decide everything.** Lead with the strongest image, put the logo in by 0.7 s, and get the first tag or words on screen by 1 s.
- **Shot length follows the style:** luxury 3.5-4.5 s; local-pro 2.5-3.5 s; bold-kinetic 1-2 s; social-native 1.5-2.5 s.
- **Overlap scenes by about 0.4 s** so the entrance transitions have something under them.
- **Tags:**
  - appear on the spoken word (`at: {"word": "shades", "offset": -0.05}`);
  - stack in slots 0-2, at most 3 at once;
  - photo scenes only.
- **Proof gets its own beat:** a stat badge counting up on the spoken number, or a kinetic card.
- **The CTA scene** shows the offer as a headline, word-synced.
- **The end card** starts about 0.6 s after the last captioned word and holds still for 5 s. The phone number can be read by the voice over it.
- **Never put text over a face.** For portrait photos in 16:9, use `panBy.wide` to keep the face in frame.

---

## 7. Art director: style frames

Before the full render, look at 5-6 stills: the hook frame, each proof beat, the CTA and the end card. With the built-in engine, run `render.py --stills`. With HyperFrames, use its preview or snapshot. Check:
- Does it look like the brand's own website made it (colours, fonts, logo)?
- Is the hero image the best one available?
- Does any frame look like a template? Fix it before rendering.

Fix and re-check until the contact sheet would pass a client review.

---

## 8. QA, brand and legal clearance

**Technical (automated).** `qa_check.py` must print ALL CLEAR. It checks:
- size, fps, yuv420p in TV range and faststart;
- that there is audio, its loudness and its peak;
- file size;
- that the end card holds still.

Run it on every engine's output.

**OneTake gates (before the final render; see onetake-studio.md):**
- [ ] Casting check passed for every asset, including backgrounds and crowds. Flagged shots go to Izzy; don't silently drop them.
- [ ] Every shipped asset has a production-asset register row: origin, licence, credit, allowed use, casting.
- [ ] Nothing from the reference register is in the video.

**Brand compliance** (contact sheet and stills):
- [ ] Brand name, phone, URL and email spelled exactly as in claims.md
- [ ] Logo sharp, not stretched or recoloured; colours and fonts from brand.md
- [ ] Tone matches the brand's own words (no hype the brand wouldn't say)

**Legal and claims clearance.** If any box fails, fix it or cut the item.
- [ ] Every on-screen and spoken claim has a ✓ row in claims.md. No superlatives ("best", "#1") unless the site proves them.
- [ ] Ratings and reviews are quoted exactly, with their source. Testimonials are real, and labelled if paid or incentivised (US FTC endorsement rules).
- [ ] Prices, discounts and deadlines match the source word for word. No invented urgency.
- [ ] Music is licensed: attached by Izzy, or generated with approval. Nothing ripped from the web.
- [ ] People: a recognisable face is from the client's own site or uploads, and flagged for Izzy's OK.
- [ ] No other brand's logo or product is the hero; competitors are not named.
- [ ] Regulated industries (health, legal, finance, alcohol): no outcome promises, and add any disclaimer the site uses. Flag the video for Izzy's review.

**Accessibility:**
- [ ] Subtitles readable on every frame (scrim, at least 4.5:1 contrast); no orphan single words except deliberate emphasis
- [ ] No flashing more than 3 times per second
- [ ] Nothing important in the top ~12% or bottom ~15% except subtitles and logo (platform UI covers them)
- [ ] No text over faces; no awkward crops (heads, hands, products)
- [ ] End card holds still for its full time; phone readable at arm's length

---

## 9. Performance lead: measurement, test plan, learning log

**KPI by purpose:**

| Purpose | KPI |
|---|---|
| lead-gen | calls, chats or forms |
| offer | redemptions (code or link) |
| awareness | reach and completion rate |
| launch | sign-ups or visits |
| trust | calls and profile visits |
| recruit | applications |
| social | saves and shares |
| explainer | completion rate, then clicks |

**Tracking.** Pick the lightest method that works, and write it into delivery.md:
- **UTM link:** `?utm_source=<platform>&utm_medium=video&utm_campaign=<brand>-<purpose>-<yyyymm>&utm_content=<concept>-h<hook#>`
- **Call-tracking number**, only if Izzy has one. Never put an untested number on screen.
- **WhatsApp click-to-chat** with a pre-filled message naming the video: `https://wa.me/<number>?text=<words>`
- **"Mention this video"** code for offline sales.

**Test plan** (Ad test pack only):
- Change one variable at a time: the hook first, then the offer.
- Run each variant to an equal budget or audience.
- Pick the winner on the KPI, not on views. Don't call it before each variant has a meaningful sample. Agree the threshold with Izzy; never invent one.

**Learning log.** Append one line per delivered video to `video-learnings.md` in Izzy's projects folder:

```
<date> | <brand> | <purpose> | <style> | <route> | <hook> | <engine> | result: <pending>
```

When results come back, fill them in. Read the log before Phase 4 next time: a style or hook type that won for a similar business goes first.

---

## 10. Delivery pack: delivery.md

**File naming:** `<brand>_<purpose>_<route>_h<hook#>_<length>s_v<version>-<format>.mp4`, e.g. `rwc_leadgen_craft_h1_27s_v1-10x17.mp4`. Pass the part before `-<format>` to `render.py --name`.

delivery.md holds, in under one page:
- **Files:** each MP4 with its format, length and size, and the QA result.
- **Concept:** the winning route (1 line), the style, and why it won (1 line).
- **Script** as spoken, and a short storyboard table.
- **Claims used,** with sources. FLAGS go first.
- **Tracking:** the exact UTM link or click-to-chat link, ready to paste.
- **Posting copy:** a 1-2 line caption per platform with the CTA. No hashtags unless the brand uses them.
- **Assumptions,** then the alternative route and the unused hooks, to offer next.
