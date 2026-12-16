#!/usr/bin/env python3
"""Original illustrations for service-area-business-window-companies.

Brand navy and gold. Every graphic is labeled as an illustration and contains no
Google logo, screenshot, rating or review. Facts on the graphics come only from
SOURCES.md (section 2026-12-16).

Usage: python3 make_service_area_graphics.py  (writes the .svg files next to it)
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
FONT = "Inter, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"


def svg(w, h, body, title):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
            'role="img" aria-label="%s" font-family="%s">\n<title>%s</title>\n%s\n</svg>\n'
            % (w, h, w, h, title, FONT, title, body))


def label(x, y, w=150):
    return ('<g><rect x="%d" y="%d" width="%d" height="26" rx="13" fill="%s" opacity=".9"/>'
            '<text x="%d" y="%d" font-size="13" font-weight="700" fill="%s" text-anchor="middle" '
            'letter-spacing="1.2">ILLUSTRATION</text></g>' % (x, y, w, NAVY, x + w / 2, y + 17, GOLD))


# ---------------------------------------------------------------- featured
def featured():
    w, h = 1200, 630
    tiles = []
    # stylized area tiles around a base pin
    cx, cy = 905, 330
    import math
    names = ["City", "ZIP code", "City", "Area", "ZIP code", "City"]
    for i, n in enumerate(names):
        a = math.radians(-90 + i * 60)
        x, y = cx + 165 * math.cos(a), cy + 165 * math.sin(a)
        tiles.append('<g><rect x="%d" y="%d" width="112" height="46" rx="12" fill="#ffffff" stroke="%s" stroke-width="2"/>'
                     '<text x="%d" y="%d" font-size="17" font-weight="650" fill="%s" text-anchor="middle">%s</text></g>'
                     % (x - 56, y - 23, GOLD, x, y + 6, NAVY, n))
        tiles.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round"/>'
                     % (cx + 40 * math.cos(a), cy + 40 * math.sin(a), cx + 120 * math.cos(a), cy + 120 * math.sin(a), GOLD))
    body = f"""
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="{NAVY2}"/></linearGradient>
 <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity=".05"/></pattern>
</defs>
<rect width="{w}" height="{h}" fill="url(#bg)"/>
<rect width="{w}" height="{h}" fill="url(#grid)"/>
<circle cx="{cx}" cy="{cy}" r="250" fill="none" stroke="{GOLD}" stroke-opacity=".55" stroke-width="2" stroke-dasharray="10 10"/>
<circle cx="{cx}" cy="{cy}" r="250" fill="{GOLD}" fill-opacity=".06"/>
{''.join(tiles)}
<g transform="translate({cx-22},{cy-58})"><path d="M22 0C10 0 0 10 0 22c0 17 22 40 22 40s22-23 22-40C44 10 34 0 22 0z" fill="{GOLD}"/><circle cx="22" cy="22" r="8" fill="{NAVY}"/></g>
<text x="{cx}" y="{cy+34}" font-size="15" fill="#dbe6f5" text-anchor="middle">Where you are based</text>
<text x="{cx}" y="{cy+268}" font-size="14" fill="{GOLD}" text-anchor="middle">Overall area: about 2 hours of driving (Google guideline)</text>
<rect x="72" y="92" width="64" height="5" rx="3" fill="{GOLD}"/>
<text x="72" y="140" font-size="18" font-weight="700" fill="{GOLD}" letter-spacing="2">GOOGLE BUSINESS PROFILE GUIDE</text>
<text x="72" y="212" font-size="56" font-weight="800" fill="#ffffff">Set Up Your</text>
<text x="72" y="278" font-size="56" font-weight="800" fill="#ffffff">Service Area</text>
<text x="72" y="344" font-size="56" font-weight="800" fill="{GOLD}">the Right Way</text>
<text x="72" y="404" font-size="22" fill="#dbe6f5">For window and door installers who</text>
<text x="72" y="436" font-size="22" fill="#dbe6f5">work at the customer's home.</text>
<text x="72" y="560" font-size="18" font-weight="700" fill="#ffffff">Impact Windows SEO</text>
<text x="72" y="586" font-size="15" fill="#a9bbd6">Sister company of RankLogic SEO</text>
{label(1010, 40)}
"""
    return svg(w, h, body, "Illustration: a home base pin surrounded by city and ZIP code service areas inside a dashed ring marking about two hours of driving")


# ---------------------------------------------------------------- 1: decision flow
def decision():
    w, h = 1200, 760

    def box(x, y, bw, bh, fill, stroke, lines, color, size=22, weight=650, head=False):
        t = "".join('<text x="%d" y="%d" font-size="%d" font-weight="%d" fill="%s" text-anchor="middle">%s</text>'
                    % (x + bw / 2, y + bh / 2 + (i - (len(lines) - 1) / 2) * (size + 12) + size / 3,
                       size + (6 if head and i == 0 else 0), 800 if head and i == 0 else (weight if not head else 500),
                       color, l)
                    for i, l in enumerate(lines))
        return '<rect x="%d" y="%d" width="%d" height="%d" rx="18" fill="%s" stroke="%s" stroke-width="2"/>%s' % (
            x, y, bw, bh, fill, stroke, t)

    def arrow(x1, y1, x2, y2, txt=None, tx=0, ty=0):
        a = '<path d="M%d %d L%d %d" stroke="%s" stroke-width="3" fill="none" marker-end="url(#ah)"/>' % (x1, y1, x2, y2, NAVY)
        if txt:
            a += ('<rect x="%d" y="%d" width="70" height="32" rx="16" fill="%s"/><text x="%d" y="%d" font-size="17" '
                  'font-weight="800" fill="%s" text-anchor="middle">%s</text>' % (tx - 35, ty - 22, GOLD, tx, ty, NAVY, txt))
        return a

    body = f"""
<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{NAVY}"/></marker></defs>
<rect width="{w}" height="{h}" fill="#ffffff"/>
<rect x="0" y="0" width="{w}" height="8" fill="{GOLD}"/>
<text x="60" y="70" font-size="15" font-weight="700" fill="{GOLD}" letter-spacing="2">DECISION GUIDE</text>
<text x="60" y="108" font-size="32" font-weight="800" fill="{NAVY}">Which profile type fits your window company?</text>
{box(300, 150, 600, 110, NAVY, NAVY, ["Do customers come to your address,", "and is it staffed during your stated hours?"], "#ffffff", 22)}
{arrow(420, 262, 250, 372, "YES", 310, 322)}
{arrow(780, 262, 950, 372, "NO", 890, 322)}
{box(60, 380, 480, 170, SOFT, GOLD, ["Hybrid business", "Show your address", "and add your service areas"], NAVY, 21, head=True)}
{box(660, 380, 480, 170, SOFT, GOLD, ["Service-area business", "Remove the address", "and list your service areas"], NAVY, 21, head=True)}
<rect x="60" y="590" width="1080" height="110" rx="18" fill="{GOLD_SOFT}" stroke="{GOLD}" stroke-width="2"/>
<text x="90" y="632" font-size="20" font-weight="800" fill="{NAVY}">Not eligible as a business address:</text>
<text x="90" y="670" font-size="19" fill="{INK}">P.O. boxes, remote mailboxes, and virtual offices that are not staffed during business hours.</text>
{label(1000, 46)}
<text x="60" y="740" font-size="14" fill="{MUTED}">Based on Google Business Profile Help: service areas and guidelines for representing your business, checked December 16, 2026.</text>
"""
    return svg(w, h, body, "Illustration: decision flow. If customers come to a staffed address, set up a hybrid profile with address and service areas. If not, remove the address and list service areas. P.O. boxes and unstaffed virtual offices are not eligible.")


# ---------------------------------------------------------------- 2: rules checklist
def rules():
    w, h = 1200, 720
    items = [
        ("Up to 20 service areas", "Google's limit per profile."),
        ("Cities, postal codes, or other areas", "Pick from named places, not a drawn circle."),
        ("No radius", "You can't set the area as a distance around your business."),
        ("About 2 hours of driving", "Overall boundary from where you are based. Google says larger areas may suit some businesses."),
        ("Remove the address if no one visits", "Keep it only if customers are served there."),
    ]
    rows = []
    for i, (t, d) in enumerate(items):
        y = 170 + i * 102
        rows.append(f'<rect x="60" y="{y}" width="1080" height="86" rx="16" fill="{SOFT if i % 2 == 0 else "#ffffff"}" stroke="{LINE}"/>')
        rows.append(f'<circle cx="112" cy="{y+43}" r="24" fill="{NAVY}"/><path d="M101 {y+43} l8 8 l15 -16" stroke="{GOLD}" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        rows.append(f'<text x="160" y="{y+38}" font-size="23" font-weight="750" fill="{NAVY}">{t}</text>')
        rows.append(f'<text x="160" y="{y+68}" font-size="18" fill="{MUTED}">{d}</text>')
    body = f"""
<rect width="{w}" height="{h}" fill="#ffffff"/>
<rect x="0" y="0" width="{w}" height="8" fill="{GOLD}"/>
<text x="60" y="70" font-size="15" font-weight="700" fill="{GOLD}" letter-spacing="2">CHECKLIST</text>
<text x="60" y="110" font-size="32" font-weight="800" fill="{NAVY}">Google's service area rules at a glance</text>
{''.join(rows)}
{label(1000, 46)}
<text x="60" y="700" font-size="14" fill="{MUTED}">Source: Google Business Profile Help, "Manage your service areas for service-area &amp; hybrid businesses," checked December 16, 2026.</text>
"""
    return svg(w, h, body, "Illustration: checklist of Google's service area rules. Up to 20 service areas; use cities, postal codes, or other areas; no radius; overall area about 2 hours of driving; remove the address if customers are not served there.")


# ---------------------------------------------------------------- 3: edit steps
def steps():
    w, h = 1200, 520
    st = [("1", "Open your", "Business Profile"), ("2", "Select", "Edit profile"), ("3", "Select", "Location"),
          ("4", "Service area:", "select Edit"), ("5", "Update areas,", "then Save")]
    parts = []
    for i, (n, a, b) in enumerate(st):
        x = 60 + i * 222
        parts.append(f'<rect x="{x}" y="190" width="192" height="200" rx="20" fill="{SOFT}" stroke="{LINE}" stroke-width="2"/>')
        parts.append(f'<circle cx="{x+96}" cy="190" r="34" fill="{NAVY}" stroke="#ffffff" stroke-width="5"/>')
        parts.append(f'<text x="{x+96}" y="201" font-size="30" font-weight="800" fill="{GOLD}" text-anchor="middle">{n}</text>')
        parts.append(f'<text x="{x+96}" y="285" font-size="20" fill="{MUTED}" text-anchor="middle">{a}</text>')
        parts.append(f'<text x="{x+96}" y="317" font-size="21" font-weight="750" fill="{NAVY}" text-anchor="middle">{b}</text>')
        if i < len(st) - 1:
            parts.append(f'<path d="M{x+198} 290 l18 0" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>')
    body = f"""
<rect width="{w}" height="{h}" fill="#ffffff"/>
<rect x="0" y="0" width="{w}" height="8" fill="{GOLD}"/>
<text x="60" y="70" font-size="15" font-weight="700" fill="{GOLD}" letter-spacing="2">STEP BY STEP</text>
<text x="60" y="110" font-size="32" font-weight="800" fill="{NAVY}">How to edit your service areas</text>
{''.join(parts)}
<text x="60" y="450" font-size="18" fill="{INK}">Menu names can change. If yours look different, follow the current steps in Google Business Profile Help.</text>
{label(1000, 46)}
<text x="60" y="495" font-size="14" fill="{MUTED}">Steps from Google Business Profile Help, checked December 16, 2026. Not a screenshot of Google.</text>
"""
    return svg(w, h, body, "Illustration: five steps to edit service areas. Open your Business Profile, select Edit profile, select Location, select Edit next to Service area, add or remove areas and save.")


if __name__ == "__main__":
    out = {
        "service-area-featured.svg": featured(),
        "service-area-decision.svg": decision(),
        "service-area-rules.svg": rules(),
        "service-area-steps.svg": steps(),
    }
    for name, s in out.items():
        assert "\u2014" not in s
        (HERE / name).write_text(s, encoding="utf-8")
        print("wrote", name)
