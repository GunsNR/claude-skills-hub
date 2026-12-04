# Production pipeline (built-in Remotion engine)

Use this for engine row 7 in `engine-routing.md`, and for any fallback. Everything runs locally and free. On Windows Git Bash, type `python` where this says `python3`.

`S` = this skill folder. `P` = the project folder.

## Command order
```bash
bash S/scripts/setup.sh                       # once per machine / cloud session
bash S/scripts/new_project.sh P               # copies the template, npm install
python3 S/scripts/fetch_fonts.py P "Playfair Display:700,600i" "Montserrat:500,600,700,800"
python3 S/scripts/prep_images.py P hero=work/assets/a.jpg room=work/assets/b.webp --logo logo=work/assets/logo.png
# write P/work/script.json (script-rules.md)
python3 S/scripts/voiceover.py P              # -> work/vo_raw.wav, prints length + words/sec
python3 S/scripts/align_captions.py P         # -> src/captions.json, work/word_index.txt
# write P/src/plan.json (below), then: (cd P && npx tsc --noEmit)
python3 S/scripts/mix_audio.py P --duration 27 [--music work/assets/track.mp3]
python3 S/scripts/render.py P --stills 1.5,6,12,19,24      # contact sheet: look before rendering
python3 S/scripts/render.py P --name acme_leadgen_craft_h1_27s_v1 [--formats 10x17,9x16,1x1]
python3 S/scripts/qa_check.py P/out/acme_leadgen_craft_h1_27s_v1-10x17.mp4 --expect 1080x1836 --hold 21.8 26.4
```

Keep the 0.6 s voice delay the same in `align_captions.py` and `mix_audio.py`; both default to it.

## plan.json reference
The full types are in `assets/remotion-template/src/types.ts`. A complete worked example is `references/example-plan.json`, with its script in `example-script.json`. Its facts belong to Rockland (contact details replaced with placeholders); never reuse them for another brand.

**TimeRef.** Any time value is either seconds or a spoken word:
- seconds: `4.3`
- a word: `{"word": "estimate", "occurrence": 1, "offset": -0.05, "edge": "start"}`

Words are matched case- and punctuation-insensitively against `src/captions.json`. A word that isn't spoken throws an error at render time, so check `work/word_index.txt` first.

**Top level:**

| Key | What it holds |
|---|---|
| `meta` | `title`, `purpose`, `style` (a style ID), `fps` (30), `duration` (seconds, including the end-card hold and fade), `formats` |
| `brand` | `colors` (`primary`, `accent`, `light`, `accentDark`, optional `text`), `fonts` (`display`/`body` as `{family, weights}`), `logo` (`src`, `card`: white, dark or none) |
| `audio` | `{"src": "mix.mp3"}` (written by mix_audio.py) |
| `captions` | `{"show": true, "emphasis": [6-10 lowercase words]}` |
| `logoBug` | `{"show": false}` hides the corner logo |
| `scenes` | the scenes, in order (below) |
| `chips` | tags (below) |
| `endCard` | the info card (below) |
| `fadeOut` | seconds of fade at the very end (0.4) |

**Scenes** all take `start`, `end` and `enter` (none, fade, zoom, wipeUp, wipeLeft, slideUp or blur; the default comes from the style). Overlap neighbours by about 0.4 s.

| Type | Fields |
|---|---|
| `photo` | `src` (`img/x.jpg`); `pan` [from, to] from 0 to 1 along the overflow axis; `panBy` {tall, square, wide} to override pan per layout; `zoom` [1, 1.08]; `stat` {value, prefix, suffix, decimals, label, at} (a count-up badge) |
| `video` | `src` (`clips/x.mp4` in public/); `trimStart`; `playbackRate`; `stat` |
| `kinetic` | `background` (primary, accent or light); `eyebrow`; `lines` [{text, at, accent, italic}]; `footer` |
| `cta` | optional photo `src`, `pan`, `panBy`, `zoom`; `label`; `lines` (word-synced headline) |

**Chips:** `{"text": "Motorized Shades", "at": {"word": "motorized"}, "until": 7.9, "slot": 0}`. Slots 0-2 stack from about 22% down the frame. Use them on photo scenes only, at most 3 at once.

**End card:**
- `start`
- `theme` (light or dark)
- `eyebrow`
- `headline` (1-2 lines)
- `sub`
- `action` {label, primary, lines}
- `checklist` (at most 3 sourced claims; hidden in square formats)
- `rating` (only if sourced)
- `footer` (service area)

It holds still from `start` to the end.

## Layouts (automatic)
| Layout | Formats |
|---|---|
| tall | 10x17, 9x16 |
| square | 1x1, 4x5 |
| wide | 16x9 |

Text sizes scale with the frame. The end card is a row in wide and a column elsewhere. Write one plan, then render any format.

## Voices
See `script-rules.md`. The defaults are `am_michael` (male) and `af_heart` (female); the Kokoro v1.0 English voices are listed there.

## Troubleshooting
| Symptom | Fix |
|---|---|
| Render times out loading fonts | Fonts must be local: run `fetch_fonts.py`. Never load fonts.googleapis.com at render time. |
| `word "x" not found` | The word isn't in captions.json. Check `work/word_index.txt` for the spelling, or use seconds. |
| Colours look washed out or crushed on the phone | You sent Remotion's raw file. Use `render.py`'s encode (yuv420p, TV range). |
| The voice sounds quieter in stereo | Don't upmix with `-ac 2` (it loses 3 dB). `mix_audio.py` already uses pan. |
| A video scene ignores cover/contain | `@remotion/media` `<Video>` takes the `objectFit` prop, not a style. The template already does this. |
| An image download returns 403 | Try once via a fetch tool, then a Firecrawl screenshot, then ask Izzy to upload. Don't invent visuals. |
| Photos look soft | Re-run `prep_images.py`: the AI upscale starts at 1.25x. Logos and flyers use `--logo` / `--text`. |
| A face is cropped in 16:9 | Add `"panBy": {"wide": [0.12, 0.3]}` to that scene. |
| The browser isn't found | Set `REMOTION_BROWSER_EXECUTABLE` to Chrome or chrome-headless-shell. `render.py` auto-detects Playwright's copy. |
| `npx` fails on Windows | `render.py` uses `npx.cmd` automatically. Run commands from Git Bash, not cmd. |
| `python3` isn't found on Windows | Use `python`. |
