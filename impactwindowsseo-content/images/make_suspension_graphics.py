#!/usr/bin/env python3
"""Original illustrations for google-business-profile-suspended-window-installers.

Brand navy and gold, helpers shared with make_core_web_vitals_graphics.py. Every
graphic is labeled as an illustration. No Google logo, no screenshot, no rating
or review. The business shown is a placeholder. Facts come only from SOURCES.md
(section 2026-12-22).

Usage: python3 make_suspension_graphics.py  (writes the .svg files next to it)
The featured PNG is rendered from the featured SVG with Chromium at 1200x630.
"""
from make_core_web_vitals_graphics import (
    GOLD, GOOD, HERE, INK, LINE, MUTED, NAVY, NAVY2, POOR, SOFT, header, label, svg)

DARK_GOLD = "#8a6d12"


def text(x, y, s, size=18, fill=INK, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}">{s}</text>')


def tick(x, y, c=GOLD, s=1.0):
    return (f'<path d="M{x} {y} l{7*s} {8*s} l{14*s} {-16*s}" fill="none" stroke="{c}" '
            f'stroke-width="{4*s}" stroke-linecap="round" stroke-linejoin="round"/>')


# ---------------------------------------------------------------- featured
def featured():
    w, h = 1200, 630
    steps = ["Read the reason", "Fix the profile", "Gather documents", "Appeal once"]
    rows = []
    for i, s in enumerate(steps):
        y = 318 + i * 50
        rows.append(f'<circle cx="772" cy="{y-6}" r="15" fill="{NAVY}"/>')
        rows.append(text(772, y, str(i + 1), 16, GOLD, 800, "middle"))
        rows.append(text(802, y, s, 21, INK, 650))
    body = f"""
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="{NAVY2}"/></linearGradient>
 <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity=".05"/></pattern>
</defs>
<rect width="{w}" height="{h}" fill="url(#bg)"/>
<rect width="{w}" height="{h}" fill="url(#grid)"/>
<rect x="738" y="122" width="410" height="400" rx="24" fill="{GOLD}" fill-opacity=".28"/>
<rect x="724" y="108" width="410" height="400" rx="24" fill="#ffffff"/>
<g transform="translate(756 142)"><rect width="66" height="66" rx="16" fill="{SOFT}" stroke="{LINE}" stroke-width="2"/>
<rect x="15" y="14" width="36" height="38" rx="3" fill="none" stroke="{NAVY}" stroke-width="4"/><path d="M33 14v38M15 33h36" stroke="{NAVY}" stroke-width="4"/></g>
{text(842, 168, "Your Window Company", 22, NAVY, 750)}
<rect x="842" y="182" width="128" height="30" rx="15" fill="{POOR}"/>
{text(906, 202, "Suspended", 15, "#ffffff", 700, "middle")}
<path d="M756 246H1102" stroke="{LINE}" stroke-width="2"/>
{text(756, 280, "THE PLAN", 14, DARK_GOLD, 700)}
{''.join(rows)}
<rect x="72" y="92" width="64" height="5" rx="3" fill="{GOLD}"/>
<text x="72" y="140" font-size="18" font-weight="700" fill="{GOLD}" letter-spacing="2">GOOGLE BUSINESS PROFILE</text>
{text(72, 212, "Profile suspended?", 56, "#ffffff", 800)}
{text(72, 280, "A fix-it plan for", 56, "#ffffff", 800)}
{text(72, 348, "window installers", 56, GOLD, 800)}
{text(72, 408, "Check the rules, collect your proof,", 22, "#dbe6f5")}
{text(72, 440, "and make your one appeal count.", 22, "#dbe6f5")}
{text(72, 560, "Impact Windows SEO", 18, "#ffffff", 700)}
{text(72, 586, "Sister company of RankLogic SEO", 15, "#a9bbd6")}
{label(984, 560)}
"""
    return svg(w, h, body, "Illustration: a placeholder window company profile marked Suspended with a four-step plan, read the reason, fix the profile, gather documents, appeal once")


# ---------------------------------------------------------------- 1: rule check
def rules():
    w, h = 1200, 720
    rows = [
        ("Business name", "Taglines, phone numbers, product or city add-ons", "Only the real-world name on your signs and website"),
        ("Address", "P.O. box, remote mailbox, unstaffed virtual office", "The real place your business operates from"),
        ("Home-based office", "Home address showing to the public", "Address hidden, service area set"),
        ("Number of profiles", "Extra profiles for the same business", "One, unless a location has its own staff and area"),
        ("Phone and website", "Numbers or links that redirect elsewhere", "A number you control and your own website"),
    ]
    p = [f'<rect x="60" y="146" width="1080" height="50" rx="12" fill="{NAVY}"/>',
         text(84, 178, "Check this", 18, GOLD, 700), text(330, 178, "Conflicts with the guidelines", 18, "#ffffff", 700),
         text(760, 178, "What Google asks for", 18, "#ffffff", 700)]
    for i, (a, bad, good) in enumerate(rows):
        y = 208 + i * 84
        p.append(f'<rect x="60" y="{y}" width="1080" height="74" rx="14" fill="{SOFT if i % 2 == 0 else "#ffffff"}" stroke="{LINE}"/>')
        p.append(text(84, y + 44, a, 20, NAVY, 750))
        p.append(f'<path d="M331 {y+30} l14 14 M345 {y+30} l-14 14" stroke="{POOR}" stroke-width="4" stroke-linecap="round"/>')
        p.append(tick(760, y + 37, GOOD, .8))
        for x, s, lim in ((358, bad, 38), (790, good, 34)):
            words, lines = s.split(), [""]
            for wd in words:
                if len(lines[-1]) + len(wd) + 1 > lim:
                    lines.append("")
                lines[-1] = (lines[-1] + " " + wd).strip()
            assert len(lines) <= 2, s
            y0 = y + 44 if len(lines) == 1 else y + 32
            for j, l in enumerate(lines):
                p.append(text(x, y0 + j * 25, l, 18))
    body = f"""
<rect width="{w}" height="{h}" fill="#ffffff"/>
{header("BEFORE YOU APPEAL", "Five things to check on your profile")}
{''.join(p)}
{label(990, 46)}
{text(60, 662, "The reason shown in the appeals tool comes first. Use this list to catch anything else.", 17)}
{text(60, 694, "Source: Google's Guidelines for representing your business, checked December 22, 2026. Not a screenshot of Google.", 14, MUTED)}
"""
    return svg(w, h, body, "Illustration: five things to check before appealing a suspended profile: business name, address, home-based office, number of profiles, phone and website")


# ---------------------------------------------------------------- 2: evidence
def evidence():
    w, h = 1200, 640
    docs = ["Official business registration", "Business license", "Tax certificates", "Utility bill: electricity, phone, water, internet"]
    p = []
    for i, d in enumerate(docs):
        y = 156 + i * 92
        p.append(f'<rect x="60" y="{y}" width="560" height="76" rx="16" fill="{SOFT}" stroke="{LINE}" stroke-width="2"/>')
        p.append(f'<g transform="translate(82 {y+15})"><path d="M0 0h24l12 12v34H0z" fill="#ffffff" stroke="{NAVY}" stroke-width="3" stroke-linejoin="round"/><path d="M8 20h20M8 28h20M8 36h12" stroke="{GOLD}" stroke-width="3"/></g>')
        p.append(text(140, y + 45, d, 20, NAVY, 650))
    def card(y, kicker):
        return (f'<rect x="740" y="{y}" width="400" height="136" rx="18" fill="{NAVY}"/>'
                + text(768, y + 34, kicker, 14, GOLD, 700)
                + text(768, y + 72, "Your Window Company", 23, "#ffffff", 750)
                + text(768, y + 106, "Your street address, city, ZIP", 18, "#dbe6f5"))
    body = f"""
<rect width="{w}" height="{h}" fill="#ffffff"/>
{header("YOUR EVIDENCE FOLDER", "Documents Google says can help an appeal")}
{''.join(p)}
{card(156, "ON THE DOCUMENT")}
{card(372, "ON THE PROFILE")}
<circle cx="940" cy="332" r="30" fill="{GOLD}" stroke="#ffffff" stroke-width="5"/>
<path d="M928 325h24M928 339h24" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/>
{text(986, 339, "should match", 20, NAVY, 750)}
<path d="M640 332h64" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/><path d="M694 322l12 10l-12 10" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
{label(990, 46)}
{text(60, 566, "Evidence is optional, and you can attach more than one file. Have it ready before you open the tool.", 18)}
{text(60, 604, "Source: Google Business Profile Help, Fix suspended or disabled profiles, checked December 22, 2026.", 14, MUTED)}
"""
    return svg(w, h, body, "Illustration: evidence for an appeal: business registration, business license, tax certificates, utility bill. The name and address on each document should match the profile")


# ---------------------------------------------------------------- 3: appeal path
def path():
    w, h = 1200, 690

    def box(x, y, bw, bh, lines, fill=SOFT, stroke=LINE, ink=NAVY, sub=MUTED):
        o = [f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="18" fill="{fill}" stroke="{stroke}" stroke-width="2"/>']
        y0 = y + bh / 2 - (len(lines) - 1) * 13 + 7
        for i, l in enumerate(lines):
            o.append(text(x + bw / 2, round(y0 + i * 26), l, 21 if i == 0 else 17, ink if i == 0 else sub, 750 if i == 0 else 400, "middle"))
        return "".join(o)

    def arrow(d, tip):
        x, y, way = tip
        head = {"r": f"M{x-11} {y-9}L{x} {y}L{x-11} {y+9}", "d": f"M{x-9} {y-11}L{x} {y}L{x+9} {y-11}"}[way]
        return f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="{head}" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    body = f"""
<rect width="{w}" height="{h}" fill="#ffffff"/>
{header("THE APPEAL PATH", "What happens after a suspension")}
{box(60, 160, 310, 112, ["Read the decision", "Reason, date and policy link", "are in the appeals tool"])}
{box(445, 160, 310, 112, ["Fix and gather", "Follow the guidelines,", "collect your documents"])}
{box(830, 160, 310, 112, ["Submit the appeal", "One submission only,", "so attach everything first"], NAVY, NAVY, "#ffffff", "#dbe6f5")}
{arrow("M382 216H430", (432, 216, "r"))}
{arrow("M767 216H815", (817, 216, "r"))}
{arrow("M985 284V316", (985, 318, "d"))}
{box(830, 332, 310, 96, ["Google reviews it", "Up to 5 business days,", "decision comes by email"])}
{arrow("M985 440V466H600V486", (600, 488, "d"))}
{arrow("M985 440V486", (985, 488, "d"))}
{box(445, 502, 310, 96, ["Approved", "The profile is reinstated"], "#e9f4ee", GOOD, GOOD, INK)}
{box(830, 502, 310, 96, ["Not approved", "Request an additional review", "with evidence you had not added"], "#faeeec", POOR, POOR, INK)}
<rect x="60" y="332" width="310" height="266" rx="18" fill="#fbf6e4" stroke="{GOLD}" stroke-width="2"/>
{text(84, 372, "While you wait", 21, NAVY, 750)}
<path d="M84 402l14 14M98 402l-14 14" stroke="{POOR}" stroke-width="4" stroke-linecap="round"/>
{text(114, 416, "Do not create a new", 18)}
{text(114, 440, "profile for the business", 18)}
<path d="M84 470l14 14M98 470l-14 14" stroke="{POOR}" stroke-width="4" stroke-linecap="round"/>
{text(114, 484, "Do not send repeat", 18)}
{text(114, 508, "appeals for the issue", 18)}
{tick(82, 544, GOOD, .8)}
{text(114, 550, "Check the status in the", 18)}
{text(114, 574, "appeals tool", 18)}
{label(990, 46)}
{text(60, 650, "Source: Google Business Profile Help, checked December 22, 2026. A path, not a promise: Google decides each appeal.", 14, MUTED)}
"""
    return svg(w, h, body, "Illustration: the appeal path. Read the decision, fix and gather, submit one appeal, Google reviews it, then approved or not approved with a possible additional review")


if __name__ == "__main__":
    for name, s in {"suspension-featured.svg": featured(), "suspension-rules.svg": rules(),
                    "suspension-evidence.svg": evidence(), "suspension-path.svg": path()}.items():
        assert "\u2014" not in s
        (HERE / name).write_text(s, encoding="utf-8")
        print("wrote", name)
