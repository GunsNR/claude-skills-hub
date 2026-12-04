# Platform specs

All five formats are registered in the template as compositions `Ad-<format>`. The layout adapts automatically:
- **tall:** 10x17 and 9x16
- **square:** 1x1 and 4x5
- **wide:** 16x9

| Format | Pixels | Use | Layout notes |
|---|---|---|---|
| `10x17` | 1080×1836 | **WhatsApp chat** (used for the Rockland ad) | fills most phones with no crop; subtitles at 16% from the bottom |
| `9x16` | 1080×1920 | **Default.** Reels, TikTok, Shorts, Stories, WhatsApp Status; the OneTake studio's format | keep text out of the top 14% and bottom 20% (app UI) |
| `4x5` | 1080×1350 | Instagram / Facebook feed | square layout; checklist hidden on the end card |
| `1x1` | 1080×1080 | square feed, LinkedIn, marketplaces | compact end card |
| `16x9` | 1920×1080 | YouTube, website hero, TV | two-column end card; use `panBy.wide` for portrait photos |

## Delivery encode (render.py does this for every format)
- H.264 High@4.1, yuv420p, **TV range**, BT.709 tags, CRF 17, `+faststart`
- AAC 192 kbps 48 kHz stereo
- Why: Remotion's raw output is full-range `yuvj420p`. Some phones and WhatsApp re-encode it with crushed or washed-out colour. The re-encode fixes this.

## Audio targets
- The mix lands around −17 LUFS integrated and −5 dBFS true peak with the house defaults (measured on the Rockland ad). That is comfortable on phone speakers.
- Captions are always on: much feed viewing happens with the sound off.

## Size and length
- **Size:** keep files under 16 MB so they send as normal videos in WhatsApp. WhatsApp has historically capped shared media around 16 MB. Verify current limits if a longer cut is needed. The 27 s Rockland ad is 11.7 MB.
- **Length:**
  - WhatsApp Status has had a per-clip length cap (historically 30 s, reported as raised later). Verify before planning more than 30 s for Status.
  - Ads: 15-30 s performs as the safe default.
  - Platform caps change, so check live before promising a length for a specific placement.

## Safe zones (tall formats)
- **Top ~12%:** logo bug only.
- **Tags:** start at about 22% from the top.
- **Middle:** headlines and stat badges, roughly 23-60% from the top.
- **Subtitles:** sit at about 84% from the top (16% up from the bottom).
- **Bottom ~10%:** empty (app UI, captions of the platform).
