#!/usr/bin/env python3
"""Original illustrations for website-redesign-seo-checklist-window-companies.

Brand navy and gold, helpers shared with the earlier graphics scripts. Every
graphic is labeled as an illustration. All page addresses are made-up examples.
No screenshot, logo, client or result. Facts come only from SOURCES.md
(section 2026-12-24).

Usage: python3 make_redesign_graphics.py  (writes the .svg files next to it)
The featured PNG is rendered from the featured SVG with Chromium at 1200x630.
"""
from make_core_web_vitals_graphics import (
    GOLD, GOOD, HERE, INK, LINE, MUTED, NAVY, NAVY2, POOR, SOFT, header, label, svg)
from make_suspension_graphics import DARK_GOLD, text, tick


def arrow(x1, x2, y, c=GOLD):
    return (f'<path d="M{x1} {y}H{x2}M{x2-10} {y-9}L{x2} {y}L{x2-10} {y+9}" fill="none" stroke="{c}" '
            f'stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')


def cross(x, y, c=POOR):
    return f'<path d="M{x} {y}l14 14M{x+14} {y}l-14 14" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'


# ---------------------------------------------------------------- featured
def browser(x, y, w, h, title, accent):
    return f"""<g transform="translate({x} {y})">
<rect x="12" y="12" width="{w}" height="{h}" rx="18" fill="#000000" fill-opacity=".22"/>
<rect width="{w}" height="{h}" rx="18" fill="#ffffff"/>
<path d="M0 44V18a18 18 0 0 1 18-18H{w-18}a18 18 0 0 1 18 18V44z" fill="{accent}"/>
<circle cx="22" cy="22" r="5" fill="#ffffff" fill-opacity=".8"/><circle cx="40" cy="22" r="5" fill="#ffffff" fill-opacity=".55"/>
{text(w-20, 28, title, 15, "#ffffff", 700, "end")}</g>"""


def featured():
    w, h = 1200, 630
    rows = ["/impact-windows", "/sliding-doors", "/service-areas"]
    p = []
    for i, r in enumerate(rows):
        y = 206 + i * 84
        p.append(f'<rect x="668" y="{y}" width="184" height="54" rx="10" fill="{SOFT}" stroke="{LINE}" stroke-width="2"/>')
        p.append(text(684, y + 34, r, 18, MUTED, 600))
        p.append(arrow(866, 926, y + 27))
        p.append(f'<rect x="940" y="{y}" width="184" height="54" rx="10" fill="{SOFT}" stroke="{GOLD}" stroke-width="2"/>')
        p.append(text(956, y + 34, r, 18, NAVY, 700))
    body = f"""
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="{NAVY2}"/></linearGradient>
 <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity=".05"/></pattern>
</defs>
<rect width="{w}" height="{h}" fill="url(#bg)"/>
<rect width="{w}" height="{h}" fill="url(#grid)"/>
{browser(652, 126, 216, 340, "Old site", MUTED)}
{browser(924, 126, 216, 340, "New site", DARK_GOLD)}
{''.join(p)}
{text(896, 512, "Every old page gets a planned destination", 18, "#dbe6f5", 600, "middle")}
<rect x="72" y="92" width="64" height="5" rx="3" fill="{GOLD}"/>
<text x="72" y="140" font-size="18" font-weight="700" fill="{GOLD}" letter-spacing="2">WEBSITE REDESIGN CHECKLIST</text>
{text(72, 212, "New website?", 56, "#ffffff", 800)}
{text(72, 280, "Protect the pages", 56, "#ffffff", 800)}
{text(72, 348, "that bring calls", 56, GOLD, 800)}
{text(72, 408, "An SEO checklist for window and door", 22, "#dbe6f5")}
{text(72, 440, "companies planning a redesign.", 22, "#dbe6f5")}
{text(72, 560, "Impact Windows SEO", 18, "#ffffff", 700)}
{text(72, 586, "Sister company of RankLogic SEO", 15, "#a9bbd6")}
{label(990, 560)}
"""
    return svg(w, h, body, "Illustration: pages on an old window company website, each with an arrow to its place on the new website")


# ---------------------------------------------------------------- 1: URL map
def urlmap():
    w, h = 1200, 640
    rows = [
        ("/impact-windows", "Keep", "/impact-windows", "Same address. No redirect needed.", GOOD),
        ("/services/sliding-doors.html", "Move", "/impact-sliding-doors", "Same topic, new address. 301 redirect.", DARK_GOLD),
        ("/casement-info + /casement-faq", "Merge", "/casement-windows", "Two pages become one. Redirect both.", DARK_GOLD),
        ("/spring-promo-2019", "Retire", "No new page", "Nothing replaces it. Return a 404 or 410.", POOR),
    ]
    p = [f'<rect x="60" y="146" width="1080" height="50" rx="12" fill="{NAVY}"/>',
         text(84, 178, "Old address", 18, GOLD, 700), text(452, 178, "Decision", 18, GOLD, 700),
         text(640, 178, "New address and what to do", 18, GOLD, 700)]
    for i, (old, dec, new, what, c) in enumerate(rows):
        y = 210 + i * 90
        p.append(f'<rect x="60" y="{y}" width="1080" height="80" rx="14" fill="{SOFT if i % 2 == 0 else "#ffffff"}" stroke="{LINE}"/>')
        p.append(text(84, y + 47, old, 19, INK, 600))
        p.append(f'<rect x="452" y="{y+22}" width="104" height="36" rx="18" fill="{c}"/>')
        p.append(text(504, y + 46, dec, 17, "#ffffff", 700, "middle"))
        p.append(arrow(576, 616, y + 40))
        p.append(text(640, y + 36, new, 20, NAVY, 750))
        p.append(text(640, y + 62, what, 17, MUTED))
    body = f"""
<rect width="{w}" height="{h}" fill="#ffffff"/>
{header("THE URL MAP", "Give every old page one of four decisions")}
{''.join(p)}
{label(990, 46)}
{text(60, 610, "Example addresses only. Redirect and 404 guidance: Google Search Central, checked December 24, 2026.", 14, MUTED)}
"""
    return svg(w, h, body, "Illustration: a URL map with four decisions, keep, move, merge and retire, with a made-up example address for each")


# ---------------------------------------------------------------- 2: redirects
def redirects():
    w, h = 1200, 640

    def pill(x, y, bw, s, fill="#ffffff", ink=NAVY, stroke=LINE):
        return (f'<rect x="{x}" y="{y}" width="{bw}" height="52" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
                + text(x + bw / 2, y + 33, s, 17, ink, 650, "middle"))
    olds = ["/impact-glass", "/patio-sliders", "/casement"]
    news = ["/impact-windows", "/sliding-doors", "/casement-windows"]
    left, right = [], []
    for i, o in enumerate(olds):
        y = 236 + i * 72
        left.append(pill(84, y, 170, o))
        left.append(f'<path d="M264 {y+26}L372 334" stroke="{POOR}" stroke-width="4" stroke-linecap="round"/>')
        right.append(pill(644, y, 170, o))
        right.append(arrow(828, 900, y + 26, GOOD))
        right.append(pill(914, y, 202, news[i], "#e9f4ee", NAVY, GOOD))
    body = f"""
<rect width="{w}" height="{h}" fill="#ffffff"/>
{header("REDIRECTS", "Send each old page to its closest match")}
<rect x="60" y="146" width="520" height="424" rx="20" fill="#fdf6f5" stroke="{POOR}" stroke-width="2"/>
<rect x="620" y="146" width="520" height="424" rx="20" fill="{SOFT}" stroke="{GOOD}" stroke-width="2"/>
{cross(84, 178)}{text(114, 192, "Everything to the home page", 21, NAVY, 750)}
{tick(644, 185, GOOD, .8)}{text(676, 192, "Page to matching page", 21, NAVY, 750)}
{''.join(left)}{pill(386, 308, 170, "Home page", POOR, "#ffffff", POOR)}
{''.join(right)}
{text(84, 488, "The visitor asked for sliding doors", 18)}
{text(84, 514, "and got a general page. Google may", 18)}
{text(84, 540, "treat this as a soft 404 error.", 18)}
{text(644, 488, "The visitor lands on the topic they", 18)}
{text(644, 514, "wanted. Use a permanent redirect,", 18)}
{text(644, 540, "in one hop, straight to the final page.", 18)}
{label(990, 46)}
{text(60, 610, "Example addresses only. Source: Google Search Central, site moves with URL changes, checked December 24, 2026.", 14, MUTED)}
"""
    return svg(w, h, body, "Illustration: on the left, three old pages all redirect to the home page, marked wrong. On the right, each old page redirects to its matching new page, marked right")


# ---------------------------------------------------------------- 3: timeline
def timeline():
    w, h = 1200, 640
    cols = [
        ("Before launch", ["Save your Search Console", "numbers", "List and map every page", "Keep the draft site out of", "Google with noindex"], [0, 2, 3]),
        ("Launch day", ["Turn on the redirects", "Remove noindex and any", "robots.txt block", "Test your top pages and", "every form and phone link", "Submit the new sitemap"], [0, 1, 3, 5]),
        ("After launch", ["Watch the page indexing", "and Performance reports", "Fix 404s and bad redirects", "Update links you control", "Keep redirects for at least", "a year"], [0, 2, 3, 4]),
    ]
    p = [f'<path d="M100 180H1100" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>']
    for i, (t, lines, starts) in enumerate(cols):
        x = 60 + i * 370
        mid = i == 1
        p.append(f'<circle cx="{x+170}" cy="180" r="25" fill="{NAVY}" stroke="#ffffff" stroke-width="6"/>')
        p.append(text(x + 170, 187, str(i + 1), 20, GOLD, 800, "middle"))
        p.append(f'<rect x="{x}" y="224" width="340" height="330" rx="20" fill="{NAVY if mid else SOFT}" stroke="{NAVY if mid else LINE}" stroke-width="2"/>')
        p.append(text(x + 28, 268, t, 24, GOLD if mid else NAVY, 800))
        y = 312
        for j, l in enumerate(lines):
            if j in starts:
                y += 14 if j else 0
                p.append(tick(x + 28, y - 7, GOLD, .75))
            p.append(text(x + 56, y, l, 18, "#ffffff" if mid else INK))
            y += 27
    body = f"""
<rect width="{w}" height="{h}" fill="#ffffff"/>
{header("LAUNCH PLAN", "What to do before, during and after launch")}
{''.join(p)}
{label(990, 46)}
{text(60, 606, "Built from Google Search Central guidance, checked December 24, 2026, plus our own launch checks (forms and phone links).", 14, MUTED)}
"""
    return svg(w, h, body, "Illustration: a three-part launch plan. Before launch save numbers, map pages and use noindex. Launch day redirects, remove blocks, test, submit sitemap. After launch watch reports, fix errors, update links, keep redirects")


if __name__ == "__main__":
    for name, s in {"redesign-featured.svg": featured(), "redesign-url-map.svg": urlmap(),
                    "redesign-redirects.svg": redirects(), "redesign-timeline.svg": timeline()}.items():
        assert "\u2014" not in s
        (HERE / name).write_text(s, encoding="utf-8")
        print("wrote", name)
