# Script rules (copywriter)

The script is `work/script.json`. These rules make a free local voice (Kokoro) sound like a calm human announcer, and they keep the subtitles clean. Izzy's feedback that produced them: make the wording "sharper and clearer", make it "smoother… like a normal human", and give a "natural male voice".

## Format
```json
{
  "voice": "am_michael",
  "speed": 1.0,
  "lang": "en-us",
  "lines": [
    {"text": "The right window treatment | changes the entire room.", "pause": 0.45},
    {"text": "Get your free | in-home estimate today.", "pause": 0.5},
    {"text": "Call five five five, two zero one, four four zero zero.", "pause": 0, "caption": false}
  ]
}
```
- One line = one sentence. The pause after each line is usually 0.45 s, and 0.5 s before the end card.
- `|` marks a subtitle page break. It is removed from speech. Aim for 2-4 words per page, and break at natural phrase boundaries.
- `"caption": false` keeps a line out of the subtitles. Use it for the phone number read over the end card, which shows the number on screen anyway.

## Writing for the voice
1. **Short sentences.** 6-18 words, one idea each. No semicolons, no em dashes and no parentheses, because the voice mangles them.
2. **Spell numbers the way they should be heard:** "thirty-five years", "two thousand twenty-six". The subtitles show the spoken form, so pick forms that read well. The end card shows "35+".
3. **Phone numbers** go in digit groups with commas: "five five five, two zero one, four four zero zero". Don't use "double two"; it sounds unnatural.
4. **Acronyms:** write them as spoken ("H-V-A-C" or "heating and cooling"). A brand name in capitals might be spelled out letter by letter, so check it by ear.
5. **Domains:** say "Rockland Window Covering dot com" only when there is no phone number. Prefer showing the URL on screen.
6. **Contractions** sound human: "we're", "you'll", "it's".
7. **No filler hype** ("amazing", "incredible", "best ever"). Use concrete nouns and verbs from the site.
8. **Brand names:** use the exact on-screen name, and say it once in the proof beat and once at the CTA at most.
9. **Mark emphasis words** (6-10) in `plan.json → captions.emphasis`: the brand name, the key benefit, numbers, the offer.

## Pronunciation check
After `voiceover.py`, read the printed "Heard:" line from `align_captions.py`. It is what a listener hears.
- If the brand name comes back wrong, respell it phonetically in the script (e.g. "Pharma-Cee" → "Farmacy").
- A different subtitle spelling is not possible per word yet, so choose wording that reads and sounds right.
- Misheard joins like "in-home" → "and home" are fine. The subtitles always use the script spelling.

## Voice pick (Kokoro v1.0, all local and free)
- **American male:** `am_michael` (default, approved), `am_adam`, `am_eric`, `am_liam`, `am_onyx` (deep), `am_fenrir` (punchy), `am_puck` (casual), `am_echo`. `am_santa` is novelty; avoid it.
- **American female:** `af_heart` (default female), `af_bella`, `af_nicole` (soft), `af_sarah`, `af_nova`, `af_sky`, `af_jessica`, `af_river`, `af_kore`, `af_aoede`, `af_alloy`.
- **British:** `bm_george`, `bm_daniel`, `bm_lewis`, `bm_fable` · `bf_emma`, `bf_alice`, `bf_isabella`, `bf_lily`.
- **Speed:** 0.95-1.05 sounds human, 1.1 is the maximum for energetic styles, and below 0.9 drags.
- Quality varies by voice, so listen before switching from the defaults. `am_michael` and `af_heart` are the most natural in practice.

## Word budget check
`voiceover.py` prints total length and words/sec. If the story runs past the purpose's CTA beat, cut words; don't speed up the voice. A lead-gen story is about 45-50 words before the end card.
