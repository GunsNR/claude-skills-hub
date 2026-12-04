# Style library

Six art-direction presets are built into the template (`src/styles.ts`). The brand supplies colours, fonts and logo; the style decides how they move, how subtitles behave and how loud the design is. Set it in `plan.json → meta.style`. All six were rendered and checked on the Rockland test project (Dec 2026).

## Selection matrix (pick in this order)

**1. Brand archetype → base style**

| Archetype (from brand.md) | Typical businesses | Base style |
|---|---|---|
| Craftsman-Premium | interiors, window treatments, custom homes, real estate, med-spa, jewellery, law, fine dining | `luxury-editorial` |
| Trusted-Local-Pro | HVAC, roofing, plumbing, electrical, cleaning, movers, auto, dental, pest control | `local-pro` |
| Bold-Challenger | gyms, fitness, events, sales-driven retail, nightlife, sports | `bold-kinetic` |
| Modern-Innovator | SaaS, apps, agencies, fintech, IT services, B2B, clinics with tech angle | `clean-tech` |
| Warm-Caretaker | restaurants, cafés, bakeries, boutiques, wellness, childcare, senior care, nonprofits | `warm-lifestyle` |
| Friendly-Everyday | creators, local shops on social, recruiting, community | `social-native` |

**2. Purpose adjustments.** Keep the base style unless a row below says to change it.
- **Offer / sale:** a premium brand stays premium. Use `luxury-editorial` with the offer as the CTA headline. Everyone else uses `bold-kinetic`.
- **Organic social post or recruiting:** `social-native`, unless the brand is premium.
- **Launch:** `clean-tech` for tech, `bold-kinetic` for consumer products.
- **Trust / reviews:** keep the base style and add a rating stat badge, but only with a sourced rating.

**3. Platform.** 16:9 YouTube or website versions of `social-native` look out of place, so use the base style there.

If two styles fit equally, choose the calmer one for higher-ticket services and the louder one for impulse buys.

---

## The six styles

### luxury-editorial: "quiet confidence"
- **Look:** a serif display font with an italic serif for emphasis words, thin accent outlines, deep scrims, and a cream light end card.
- **Motion:** slow pans (3.5-4.5 s shots), soft fades and wipes, a ring stat badge. Nothing bounces.
- **Subtitles:** the sans body font, with emphasis words in gold italic serif and unspoken words dimmed.
- **Tags:** outline pills with a glowing dot.
- **Default fonts:** Playfair Display (700, 600i) + Montserrat (500, 600, 700, 800).
- **Voice:** `am_michael` 0.95-1.0. Calm, unhurried.
- **Music brief:** soft piano, light jazz or neo-soul, 80-100 BPM, no vocals.
- **Proven:** the Rockland Window Covering ad (approved by Izzy, Nov 2026).

### local-pro: "the people you can trust"
- **Look:** condensed bold uppercase headlines, white check-tags with an accent tick, and a dark end card with a big accent call box.
- **Motion:** 2.5-3.5 s shots, wipe-left transitions, stat badges for years, jobs or ratings.
- **Subtitles:** uppercase heavy, with emphasis words in the accent colour.
- **Default fonts:** Barlow Condensed (700, 800) + Barlow (500, 600, 700, 800).
- **Voice:** `am_michael` or `am_adam` 1.0-1.05. Friendly, direct.
- **Music brief:** upbeat acoustic or light corporate, 100-120 BPM.

### bold-kinetic: "can't scroll past it"
- **Look:** huge uppercase condensed type, solid accent blocks behind emphasis words, and a highlighted active word.
- **Motion:** 1-2 s shots, zoom entrances, fast word pops. Headlines are scaled up 25%.
- **Subtitles:** the display font in uppercase, with an accent box on the active word.
- **Tags:** solid accent blocks.
- **Default fonts:** Anton (400) + Inter (500, 600, 700, 800).
- **Voice:** `am_michael` 1.05-1.1, energetic. `am_fenrir` is punchier; test it first.
- **Music brief:** punchy electronic or hip-hop, 120-140 BPM, a strong downbeat on scene cuts.

### clean-tech: "smart and simple"
- **Look:** geometric sans, slightly tight tracking, glass cards, gradient glow, and a dark end card.
- **Motion:** slide-up entrances, 2.5-3.5 s shots, calm easing.
- **Subtitles:** sentence case, with emphasis in the accent colour.
- **Tags:** dark glass cards with a glowing dot.
- **Default fonts:** Plus Jakarta Sans (700, 800) + Inter (500, 600, 700).
- **Voice:** `am_michael` 1.0, or `af_heart` 1.0. Clear and modern.
- **Music brief:** minimal electronic or lo-fi, 90-110 BPM.

### warm-lifestyle: "feels like home"
- **Look:** a soft serif display with italic emphasis, a rounded sans body, a light end card and warm photos.
- **Motion:** blur-in entrances, gentle zooms, 3-4 s shots.
- **Subtitles:** sentence case, with emphasis in the accent italic serif.
- **Default fonts:** DM Serif Display (400, 400i) + DM Sans (500, 700).
- **Voice:** `af_heart` 0.95 or `am_michael` 0.95. Warm and smiling.
- **Music brief:** acoustic guitar, ukulele or soft folk, 85-105 BPM.

### social-native: "made for the feed"
- **Look:** heavy rounded sans, TikTok-style captions with a black outline and an accent box on the active word, light branding, a dark end card.
- **Motion:** 1.5-2.5 s shots, quick zoom entrances.
- **Subtitles:** sentence case with an outline stroke.
- **Default fonts:** Poppins (600, 700, 800, 900) as both display and body.
- **Voice:** `am_puck` or `af_bella` at 1.05; casual, first-person scripts. Test both; Kokoro voices vary in quality.
- **Music brief:** a light, licensed trending-style beat. Never rip a trending sound.

---

## Brand fit beats the preset
- Brand fonts that are Google Fonts replace the defaults. Keep the style's motion and caption rules.
- If a brand's accent fails contrast on the dark primary, lift its lightness (team-playbook §2). Don't switch styles.
- `endCard.theme` can override the style's light or dark end card. Use light for premium or warm brands with a light site, and dark for everything else.
