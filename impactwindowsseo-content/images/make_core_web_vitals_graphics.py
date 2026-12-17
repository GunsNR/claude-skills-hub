#!/usr/bin/env python3
"""Original illustrations for core-web-vitals-window-company-websites.

Brand navy and gold, same system as make_service_area_graphics.py. Every graphic
is labeled as an illustration and contains no Google logo, screenshot, score
from a real site, rating or review. Facts on the graphics come only from
SOURCES.md (section 2026-12-17).

Usage: python3 make_core_web_vitals_graphics.py  (writes the .svg files next to it)
The featured PNG is rendered from the featured SVG with Chromium.
"""
from pathlib import Path

HERE = Path(__file__).parent
NAVY = "#0b2545"
NAVY2 = "#13315c"
GOLD = "#c9a227"
GOLD_SOFT = "#f6ecc9"
INK = "#0e1726"
MUTED = "#5b6678"
LINE = "#dfe5ee"
SOFT = "#f5f8fc"
# Status colors kept muted so they sit with navy and gold.
GOOD = "#2f7d5b"
MID = "#c9a227"
POOR = "#b4483c"
FONT = "Inter, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"


def svg(w, h, body, title):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
            'role="img" aria-label="%s" font-family="%s">\n<title>%s</title>\n%s\n</svg>\n'
            % (w, h, w, h, title, FONT, title, body))


def label(x, y, w=150):
    return ('<g><rect x="%d" y="%d" width="%d" height="26" rx="13" fill="%s" opacity=".9"/>'
            '<text x="%d" y="%d" font-size="13" font-weight="700" fill="%s" text-anchor="middle" '
            'letter-spacing="1.2">ILLUSTRATION</text></g>' % (x, y, w, NAVY, x + w / 2, y + 17, GOLD))


def header(kicker, title):
    return (f'<rect width="1200" height="8" fill="{GOLD}"/>'
            f'<text x="60" y="70" font-size="15" font-weight="700" fill="{GOLD}" letter-spacing="2">{kicker}</text>'
            f'<text x="60" y="110" font-size="32" font-weight="800" fill="{NAVY}">{title}</text>')


# ---------------------------------------------------------------- featured
def featured():
    w, h = 1200, 630
    cards = [("LCP", "Loading", "2.5 s"), ("INP", "Responsiveness", "200 ms"), ("CLS", "Visual stability", "0.1")]
    parts = []
    for i, (m, what, val) in enumerate(cards):
        y = 120 + i * 140
        x = 720
        parts.append(f'<rect x="{x}" y="{y}" width="410" height="116" rx="20" fill="#ffffff" fill-opacity=".06" stroke="{GOLD}" stroke-opacity=".7" stroke-width="2"/>')
        parts.append(f'<text x="{x+30}" y="{y+52}" font-size="34" font-weight="800" fill="#ffffff">{m}</text>')
        parts.append(f'<text x="{x+30}" y="{y+86}" font-size="18" fill="#a9bbd6">{what}</text>')
        parts.append(f'<text x="{x+380}" y="{y+52}" font-size="15" fill="#a9bbd6" text-anchor="end">good at or under</text>')
        parts.append(f'<text x="{x+380}" y="{y+90}" font-size="34" font-weight="800" fill="{GOLD}" text-anchor="end">{val}</text>')
    body = f"""
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="{NAVY2}"/></linearGradient>
 <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity=".05"/></pattern>
</defs>
<rect width="{w}" height="{h}" fill="url(#bg)"/>
<rect width="{w}" height="{h}" fill="url(#grid)"/>
{''.join(parts)}
<text x="925" y="560" font-size="14" fill="{GOLD}" text-anchor="middle">Google's "good" thresholds, 75th percentile of visits</text>
<rect x="72" y="92" width="64" height="5" rx="3" fill="{GOLD}"/>
<text x="72" y="140" font-size="18" font-weight="700" fill="{GOLD}" letter-spacing="2">WEBSITE SPEED GUIDE</text>
<text x="72" y="212" font-size="54" font-weight="800" fill="#ffffff">Core Web Vitals</text>
<text x="72" y="278" font-size="54" font-weight="800" fill="#ffffff">for Window</text>
<text x="72" y="344" font-size="54" font-weight="800" fill="{GOLD}">Company Websites</text>
<text x="72" y="404" font-size="22" fill="#dbe6f5">Read the report, find the slow pages,</text>
<text x="72" y="436" font-size="22" fill="#dbe6f5">fix the usual suspects.</text>
<text x="72" y="560" font-size="18" font-weight="700" fill="#ffffff">Impact Windows SEO</text>
<text x="72" y="586" font-size="15" fill="#a9bbd6">Sister company of RankLogic SEO</text>
{label(1010, 40)}
"""
    return svg(w, h, body, "Illustration: the three Core Web Vitals with Google's good thresholds, LCP 2.5 seconds, INP 200 milliseconds, CLS 0.1, beside the headline Core Web Vitals for Window Company Websites")


# ---------------------------------------------------------------- 1: thresholds
def thresholds():
    w, h = 1200, 640
    rows = [("LCP", "Largest Contentful Paint", "Loading", "2.5 s or less", "4 s or less", "Over 4 s"),
            ("INP", "Interaction to Next Paint", "Responsiveness", "200 ms or less", "500 ms or less", "Over 500 ms"),
            ("CLS", "Cumulative Layout Shift", "Visual stability", "0.1 or less", "0.25 or less", "Over 0.25")]
    cols = [(560, "Good", GOOD), (770, "Need improvement", MID), (980, "Poor", POOR)]
    parts = []
    for x, name, c in cols:
        parts.append(f'<rect x="{x}" y="150" width="190" height="44" rx="12" fill="{c}"/>')
        parts.append(f'<text x="{x+95}" y="179" font-size="18" font-weight="750" fill="#ffffff" text-anchor="middle">{name}</text>')
    for i, (m, full, what, g, n, p) in enumerate(rows):
        y = 214 + i * 120
        parts.append(f'<rect x="60" y="{y}" width="1110" height="104" rx="16" fill="{SOFT if i % 2 == 0 else "#ffffff"}" stroke="{LINE}"/>')
        parts.append(f'<text x="90" y="{y+48}" font-size="30" font-weight="800" fill="{NAVY}">{m}</text>')
        parts.append(f'<text x="190" y="{y+44}" font-size="19" font-weight="650" fill="{INK}">{full}</text>')
        parts.append(f'<text x="190" y="{y+74}" font-size="17" fill="{MUTED}">Measures {what.lower()}</text>')
        for (x, _, c), v in zip(cols, (g, n, p)):
            parts.append(f'<text x="{x+95}" y="{y+60}" font-size="21" font-weight="750" fill="{c if c != MID else "#8a6d12"}" text-anchor="middle">{v}</text>')
    body = f"""
<rect width="{w}" height="{h}" fill="#ffffff"/>
{header("THRESHOLDS", "What counts as good, according to Google")}
{''.join(parts)}
<text x="60" y="588" font-size="17" fill="{INK}">A page group takes the status of its worst metric. Mobile and desktop are rated separately.</text>
{label(1000, 46)}
<text x="60" y="620" font-size="14" fill="{MUTED}">Source: Search Console Help, Core Web Vitals report, checked December 17, 2026. s = seconds, ms = milliseconds.</text>
"""
    return svg(w, h, body, "Illustration: Core Web Vitals thresholds table. LCP good at 2.5 seconds or less, poor over 4 seconds. INP good at 200 milliseconds or less, poor over 500 milliseconds. CLS good at 0.1 or less, poor over 0.25.")


# ---------------------------------------------------------------- 2: lab vs field
def lab_field():
    w, h = 1200, 660

    def panel(x, kicker, title, lines, fill, stroke, tcolor, kcolor, lcolor):
        out = [f'<rect x="{x}" y="150" width="520" height="400" rx="22" fill="{fill}" stroke="{stroke}" stroke-width="2"/>',
               f'<text x="{x+36}" y="204" font-size="15" font-weight="700" fill="{kcolor}" letter-spacing="2">{kicker}</text>',
               f'<text x="{x+36}" y="248" font-size="30" font-weight="800" fill="{tcolor}">{title}</text>']
        for i, l in enumerate(lines):
            y = 312 + i * 54
            out.append(f'<circle cx="{x+46}" cy="{y-7}" r="6" fill="{GOLD}"/>')
            out.append(f'<text x="{x+66}" y="{y}" font-size="20" fill="{lcolor}">{l}</text>')
        return "".join(out)

    body = f"""
<rect width="{w}" height="{h}" fill="#ffffff"/>
{header("TWO KINDS OF DATA", "Lab data vs field data in PageSpeed Insights")}
{panel(60, "FIELD DATA", "Real visitors", ["From the Chrome UX Report (CrUX)", "Covers the previous 28 days", "Judged at the 75th percentile", "Used for the pass/fail assessment"], NAVY, NAVY, "#ffffff", GOLD, "#dbe6f5")}
{panel(620, "LAB DATA", "One simulated test", ["From Lighthouse", "Runs in a simulated environment", "Gives the 0 to 100 score", "Useful for finding what to fix", "Can differ from real visits"], SOFT, GOLD, NAVY, "#8a6d12", INK)}
<text x="60" y="600" font-size="17" fill="{INK}">Low-traffic page? PageSpeed Insights may fall back to data for the whole site, or show no field data at all.</text>
{label(1000, 46)}
<text x="60" y="636" font-size="14" fill="{MUTED}">Sources: About PageSpeed Insights (developers.google.com) and web.dev Web Vitals, checked December 17, 2026.</text>
"""
    return svg(w, h, body, "Illustration: field data comes from real Chrome visitors over the previous 28 days, judged at the 75th percentile; lab data comes from a single simulated Lighthouse test that produces the 0 to 100 score.")


# ---------------------------------------------------------------- 3: workflow
def workflow():
    w, h = 1200, 540
    st = [("1", "Open the", "Core Web Vitals", "report"), ("2", "Pick the worst", "page group", "(mobile first)"),
          ("3", "Test an example", "URL in", "PageSpeed Insights"), ("4", "Fix images,", "layout shifts,", "long script tasks"),
          ("5", "Click Start", "tracking: 28-day", "monitoring")]
    parts = []
    for i, (n, a, b, c) in enumerate(st):
        x = 60 + i * 222
        parts.append(f'<rect x="{x}" y="190" width="192" height="220" rx="20" fill="{SOFT}" stroke="{LINE}" stroke-width="2"/>')
        parts.append(f'<circle cx="{x+96}" cy="190" r="34" fill="{NAVY}" stroke="#ffffff" stroke-width="5"/>')
        parts.append(f'<text x="{x+96}" y="201" font-size="30" font-weight="800" fill="{GOLD}" text-anchor="middle">{n}</text>')
        parts.append(f'<text x="{x+96}" y="275" font-size="19" fill="{MUTED}" text-anchor="middle">{a}</text>')
        parts.append(f'<text x="{x+96}" y="307" font-size="20" font-weight="750" fill="{NAVY}" text-anchor="middle">{b}</text>')
        parts.append(f'<text x="{x+96}" y="339" font-size="20" font-weight="750" fill="{NAVY}" text-anchor="middle">{c}</text>')
        if i < len(st) - 1:
            parts.append(f'<path d="M{x+198} 300 l18 0" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>')
    body = f"""
<rect width="{w}" height="{h}" fill="#ffffff"/>
{header("STEP BY STEP", "A repair loop for slow pages")}
{''.join(parts)}
<text x="60" y="468" font-size="18" fill="{INK}">Tracking only watches for the issue. Google says it does not trigger re-indexing.</text>
{label(1000, 46)}
<text x="60" y="515" font-size="14" fill="{MUTED}">Based on Search Console Help and web.dev guidance, checked December 17, 2026. Not a screenshot of Google.</text>
"""
    return svg(w, h, body, "Illustration: five-step repair loop. Open the Core Web Vitals report, pick the worst page group, test an example URL in PageSpeed Insights, fix images, layout shifts and long script tasks, then click Start tracking to begin 28-day monitoring.")


if __name__ == "__main__":
    out = {
        "core-web-vitals-featured.svg": featured(),
        "core-web-vitals-thresholds.svg": thresholds(),
        "core-web-vitals-lab-field.svg": lab_field(),
        "core-web-vitals-workflow.svg": workflow(),
    }
    for name, s in out.items():
        assert "\u2014" not in s
        (HERE / name).write_text(s, encoding="utf-8")
        print("wrote", name)
