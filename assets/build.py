#!/usr/bin/env python3
"""Builds the profile: every SVG card (dark and light, wide and narrow) and README.md itself.

Edit the content below, then run:  python3 assets/build.py
Never hand-edit README.md or the SVGs; they are regenerated from this file, which keeps the
image alt text in step with what the cards say.

Wide cards are drawn for desktop (the README column is about 830px there). Narrow cards are
drawn for phones and the sidebar layout, and README <picture> sources swap them in below
NARROW_BELOW px, so card text never renders smaller than about 11px.
"""
import datetime
from html import escape
from pathlib import Path
from urllib.parse import quote

ASSETS = Path(__file__).resolve().parent
README = ASSETS.parent / "README.md"

# --------------------------------------------------------------------------- look
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Iowan Old Style', 'Palatino Linotype', 'Noto Serif', serif"

# Warm paper and ink, one rust accent, one quiet green for "available".
# Every text colour clears 5:1 on both card and faint in both themes.
THEMES = {
    "dark": dict(card="#1c1a17", border="#3d372f", text="#ece4d8", muted="#a39888",
                 faint="#2a2622", accent="#e08a57", ok="#9cb57a"),
    "light": dict(card="#fbf8f3", border="#d6ccbd", text="#2a2420", muted="#6b6054",
                  faint="#efe8dd", accent="#9e4618", ok="#4d6833"),
}

WIDE, NARROW = 850, 440        # viewBox widths
NARROW_BELOW = 1012            # px viewport; GitHub's profile sidebar squeezes the README below this
GAP = 16                       # transparent space under each card so stacked cards breathe

# --------------------------------------------------------------------------- content
NAME = "Umesh Perera"
ROLE = "Senior QA Automation Engineer"
CERT = "ISTQB® Certified"
PLACE = "Colombo, Sri Lanka · UTC+05:30"
STATUS = "Open to opportunities"

LINKEDIN = "https://www.linkedin.com/in/umesh-chamara/"
EMAIL = "umeshchamara1996@gmail.com"

INTRO = ("I'm a Senior QA Automation Engineer (ISTQB® certified) based in Colombo, Sri Lanka, UTC+05:30. "
         "I build test automation for web, mobile and APIs, and I'm open to QA automation and SDET roles.")

HABITS = [
    ("3×", "the same manual check,", "and it gets automated"),
    ("0 retries", "a flaky test is a bug,", "not bad luck"),
    ("+ video", "steps, logs and a recording", "in every bug report"),
]
SAUSE = "https://github.com/umeshperera/SauseDemoAutomation"
HABITS_PROOF = (f'The zero-retries rule in practice: SauseDemoAutomation\'s Surefire config has '
                f'<a href="{SAUSE}/blob/main/pom.xml#L54-L58">no rerun setting</a>, and CI publishes '
                f'<a href="https://umeshperera.github.io/SauseDemoAutomation/">the full test report</a> on every push.')

REPOS = [
    ("sausedemo", "SauseDemoAutomation", SAUSE,
     "Selenium and JUnit 5 with Page Objects. Every push runs the suite in GitHub Actions "
     "and publishes the Surefire report to GitHub Pages.",
     ["JUnit 5", "Page Objects", "GitHub Actions"]),
    ("selenide", "automation-selenide-web-template", "https://github.com/umeshperera/automation-selenide-web-template",
     "A Selenide and Cucumber starter for testers who don't code: scenarios in plain English, "
     "locators kept in a spreadsheet instead of the code.",
     ["Selenide", "Cucumber", "BDD"]),
]
LANG = ("Java", "#b07219")

TOOLS = [
    ("Web", ["Selenium", "Selenide", "Cucumber", "JUnit"]),
    ("Mobile and API", ["Appium", "Postman"]),
    ("CI and build", ["GitHub Actions", "Jenkins", "Maven", "Git"]),
    ("Languages", ["Java", "JavaScript", "TypeScript", "SQL"]),
]

# state, name, description. "building" reads as settled (green); the rest as in progress (rust).
NOW = [
    ("learning", "Playwright", "fast, modern web automation"),
    ("learning", "WebdriverIO", "WebDriver, the JavaScript way"),
    ("exploring", "AI in QA", "LLM tools, and testing LLM apps"),
    ("building", "Finance app", "a PWA side project, private for now"),
]
UPDATED = datetime.date.today().strftime("%B %Y")


# --------------------------------------------------------------------------- helpers
def text_w(s, px, bold=False):
    """Rough width of sans text; good enough to size chips and wrap lines."""
    narrow = sum(ch in "iljtfrI .,·'():" for ch in s)
    wide = sum(ch in "mwMWQOGD" for ch in s)
    per = px * (0.6 if bold else 0.55)
    return (len(s) - narrow - wide) * per + narrow * per * 0.55 + wide * per * 1.35


def wrap(s, px, width, bold=False):
    lines, cur = [], ""
    for word in s.split():
        trial = f"{cur} {word}".strip()
        if cur and text_w(trial, px, bold) * 1.08 > width:   # margin: real fonts run wider than the estimate
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur] if cur else lines


def t(x, y, s, c, col="text", size=15, weight=None, anchor=None, family=SANS, italic=False):
    attrs = [f'x="{x:.1f}"', f'y="{y:.1f}"', f'font-family="{family}"', f'font-size="{size}"', f'fill="{c[col]}"']
    if weight:
        attrs.append(f'font-weight="{weight}"')
    if anchor:
        attrs.append(f'text-anchor="{anchor}"')
    if italic:
        attrs.append('font-style="italic"')
    return f'<text {" ".join(attrs)}>{escape(s)}</text>'


def card(c, w, h, title, body, style=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {w} {h + GAP}" role="img" aria-labelledby="t">
  <title id="t">{escape(title)}</title>{f'''
  <style>{style}
  </style>''' if style else ''}
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="{c['card']}" stroke="{c['border']}"/>
  {body}
</svg>
"""


def chip(c, x, y, label, size=14):
    w = text_w(label, size) + 24
    return w, (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="30" rx="15" fill="{c["faint"]}" stroke="{c["border"]}"/>'
               + t(x + 12, y + 15 + size * 0.35, label, c, "text", size))


def chips(c, x0, y, items, xmax, size=14, gap=8, row=40):
    out, x = [], x0
    for label in items:
        w = text_w(label, size) + 24
        if x > x0 and x + w > xmax:
            x, y = x0, y + row
        out.append(chip(c, x, y, label, size)[1])
        x += w + gap
    return "".join(out), y + 30


def divider(c, x1, y1, x2, y2):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c["border"]}"/>'


# --------------------------------------------------------------------------- header
# The Sinhala greeting ships as outlines (made once from Noto Sans Sinhala), so it renders
# the same on machines with no Sinhala font installed.
_upem, _adv, GREETING_D = (lambda f: (int(f[0].split()[0]), int(f[0].split()[1]), f[1]))(
    (ASSETS / "greeting-si.path").read_text(encoding="utf-8").splitlines())

HEADER_STYLE = """
    .in { animation: rise .7s cubic-bezier(.16, 1, .3, 1) backwards; }
    .ping { transform-box: fill-box; transform-origin: center; animation: ping 2s ease-out 1s 3 backwards; }
    @keyframes rise { from { opacity: 0; transform: translateY(6px); } }
    @keyframes ping { from { transform: scale(1); opacity: .6; } to { transform: scale(2.8); opacity: 0; } }
    @media (prefers-reduced-motion: reduce) { .in, .ping { animation: none; } .ping { opacity: 0; } }"""


def greeting(c, x, y, size):
    s = size / _upem
    after = x + _adv * s - 1
    return (f'<path transform="translate({x} {y}) scale({s:.4f})" d="{GREETING_D}" fill="{c["muted"]}"/>'
            + t(after, y, ", I'm", c, "muted", size))


def pill(c, x, y, anchor_right=False, size=14):
    w = text_w(STATUS, size, bold=True) + 44
    if anchor_right:
        x -= w
    return (f'<g class="in" style="animation-delay:.3s">'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="34" rx="17" fill="none" stroke="{c["ok"]}" stroke-opacity=".6"/>'
            f'<circle class="ping" cx="{x+19:.1f}" cy="{y+17}" r="4.5" fill="{c["ok"]}"/>'
            f'<circle cx="{x+19:.1f}" cy="{y+17}" r="4.5" fill="{c["ok"]}"/>'
            + t(x + 32, y + 17 + size * 0.35, STATUS, c, "ok", size, 600) + '</g>')


def role_line(c, x, y, size, with_cert=True):
    cert = (f'<tspan fill="{c["muted"]}">  ·  </tspan><tspan fill="{c["accent"]}">{escape(CERT)}</tspan>'
            if with_cert else "")
    return (f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="{size}" font-weight="600" fill="{c["text"]}">'
            f'{escape(ROLE)}{cert}</text>')


HEADER_TITLE = f"{NAME}, {ROLE}, {CERT.replace('®', '')}. {PLACE.replace(' · ', ', ')}. {STATUS}."


def header(c, layout):
    if layout == "wide":
        w, h = WIDE, 236
        body = [
            f'<g class="in">{greeting(c, 44, 64, 18)}</g>',
            f'<g class="in" style="animation-delay:.08s">{t(41, 124, NAME, c, "text", 54, 800)}</g>',
            f'<g class="in" style="animation-delay:.16s">{role_line(c, 44, 168, 22)}'
            f'{t(44, 200, PLACE, c, "muted", 16)}</g>',
            pill(c, w - 44, 40, anchor_right=True),
        ]
    else:
        w, h = NARROW, 290
        body = [
            f'<g class="in">{greeting(c, 28, 48, 17)}</g>',
            f'<g class="in" style="animation-delay:.08s">{t(26, 98, NAME, c, "text", 42, 800)}</g>',
            f'<g class="in" style="animation-delay:.16s">{role_line(c, 28, 138, 20, with_cert=False)}'
            f'{t(28, 166, CERT, c, "accent", 17, 600)}{t(28, 196, PLACE, c, "muted", 16)}</g>',
            pill(c, 28, 224, size=15),
        ]
    return card(c, w, h, HEADER_TITLE, "\n  ".join(body), HEADER_STYLE)


# --------------------------------------------------------------------------- how I work
HABITS_TITLE = "How I work. " + " ".join(f"{b}: {x} {y}." for b, x, y in HABITS)


def habits(c, layout):
    out = []
    if layout == "wide":
        w, pad, top = WIDE, 32, 30
        n = len(HABITS)
        col = (w - 2 * pad) / n
        h = top + 120
        for i, (big, a, b) in enumerate(HABITS):
            x = pad + i * col + (20 if i else 0)
            if i:
                out.append(divider(c, pad + i * col, top + 4, pad + i * col, h - 30))
            out.append(t(x, top + 40, big, c, "accent", 32, family=SERIF, italic=True))
            out.append(t(x, top + 74, a, c, "text", 15))
            out.append(t(x, top + 96, b, c, "muted", 15))
    else:
        w, pad, row = NARROW, 28, 112
        h = 12 + row * len(HABITS)
        for i, (big, a, b) in enumerate(HABITS):
            y = 12 + i * row
            if i:
                out.append(divider(c, pad, y, w - pad, y))
            out.append(t(pad, y + 44, big, c, "accent", 30, family=SERIF, italic=True))
            out.append(t(pad, y + 74, a, c, "text", 16))
            out.append(t(pad, y + 96, b, c, "muted", 16))
    return card(c, w, h, HABITS_TITLE, "\n  ".join(out))


# --------------------------------------------------------------------------- repo cards
BOOK = ("M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.25.25 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z")
ARROW = "M4 12 L12 4 M6 4 H12 V10"


def repo_title(r):
    _, name, _, desc, tags = r
    return f"{name}: {desc} {LANG[0]}. {', '.join(tags)}."


def repo(c, r, layout):
    _, name, _, desc, tags = r
    w = WIDE if layout == "wide" else NARROW
    pad = 32 if layout == "wide" else 26
    name_px = 18 if len(name) < 26 or layout == "wide" else 17
    lines = wrap(desc, 15 if layout == "wide" else 16, w - 2 * pad)
    out = [f'<path transform="translate({pad} 26)" d="{BOOK}" fill="{c["muted"]}"/>',
           t(pad + 26, 40, name, c, "accent", name_px, 700),
           f'<path transform="translate({w - pad - 16} 26)" d="{ARROW}" fill="none" stroke="{c["muted"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>']
    y = 74
    lh = 22 if layout == "wide" else 23
    for line in lines:
        out.append(t(pad, y, line, c, "muted", 15 if layout == "wide" else 16))
        y += lh
    y += 10
    px = 14 if layout == "wide" else 15
    out.append(f'<circle cx="{pad + 6}" cy="{y + 15}" r="6" fill="{LANG[1]}"/>')
    out.append(t(pad + 18, y + 20, LANG[0], c, "text", px))
    row, end = chips(c, pad + 18 + text_w(LANG[0], px) + 16, y, tags, w - pad, size=px)
    out.append(row)
    return card(c, w, end + 24, repo_title(r), "\n  ".join(out))


# --------------------------------------------------------------------------- tools
TOOLS_TITLE = "Tools. " + " ".join(f"{label}: {', '.join(items)}." for label, items in TOOLS)


def tools(c, layout):
    out = []
    if layout == "wide":
        w, pad, lab = WIDE, 32, 168
        y = 26
        for i, (label, items) in enumerate(TOOLS):
            if i:
                out.append(divider(c, pad, y - 9, w - pad, y - 9))
            out.append(t(pad, y + 20, label, c, "muted", 15, 600))
            row, end = chips(c, pad + lab, y, items, w - pad)
            out.append(row)
            y = end + 18
        h = y + 6
    else:
        w, pad = NARROW, 26
        y = 22
        for i, (label, items) in enumerate(TOOLS):
            if i:
                out.append(divider(c, pad, y - 10, w - pad, y - 10))
            out.append(t(pad, y + 16, label, c, "muted", 15, 600))
            row, end = chips(c, pad, y + 28, items, w - pad, size=15)
            out.append(row)
            y = end + 22
        h = y + 2
    return card(c, w, h, TOOLS_TITLE, "\n  ".join(out))


# --------------------------------------------------------------------------- right now
NOW_TITLE = "Right now: " + "; ".join(f"{s} {n}, {d}" for s, n, d in NOW) + "."


def now_item(c, x, y, item, width, px):
    state, name, desc = item
    col = c["ok"] if state == "building" else c["accent"]
    out = [f'<circle cx="{x + 5}" cy="{y - 5}" r="4.5" fill="{col}"/>',
           f'<text x="{x + 17}" y="{y}" font-family="{SANS}" font-size="{px - 1}" font-weight="600" fill="{col}">{state}</text>',
           t(x, y + 32, name, c, "text", 19, 700)]
    for i, line in enumerate(wrap(desc, px, width)):
        out.append(t(x, y + 60 + i * 21, line, c, "muted", px))
    return "".join(out)


def now(c, layout):
    out = []
    if layout == "wide":
        w, pad, top = WIDE, 32, 44
        n = len(NOW)
        col = (w - 2 * pad) / n
        h = top + 116
        for i, item in enumerate(NOW):
            x = pad + i * col + (18 if i else 0)
            if i:
                out.append(divider(c, pad + i * col, top - 16, pad + i * col, h - 24))
            out.append(now_item(c, x, top, item, col - 30, 15))
    else:
        w, pad, top = NARROW, 26, 44
        col, row = (w - 2 * pad) / 2, 132
        for i, item in enumerate(NOW):
            r, k = divmod(i, 2)
            x = pad + k * col + (18 if k else 0)
            y = top + r * row
            if k:
                out.append(divider(c, pad + col, y - 16, pad + col, y + 86))
            if r and not k:
                out.append(divider(c, pad, y - 26, w - pad, y - 26))
            out.append(now_item(c, x, y, item, col - 26, 16))
        h = top + row * 2 - 22
    return card(c, w, h, NOW_TITLE, "\n  ".join(out))


# --------------------------------------------------------------------------- buttons
BTN_H = 44


def button(c, key):
    if key == "linkedin":
        label = "Message me on LinkedIn"
        icon = (f'<rect x="18" y="13" width="18" height="18" rx="4" fill="{c["card"]}"/>'
                f'<text x="27" y="26.5" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="800" fill="{c["accent"]}">in</text>')
        fill, fg, stroke = c["accent"], c["card"], "none"
    else:
        label = "Email"
        icon = (f'<rect x="18" y="15" width="18" height="14" rx="2.5" fill="none" stroke="{c["text"]}" stroke-width="1.8"/>'
                f'<path d="M19 17 l8 6 l8 -6" fill="none" stroke="{c["text"]}" stroke-width="1.8" stroke-linejoin="round"/>')
        fill, fg, stroke = c["card"], c["text"], c["border"]
    w = round(46 + text_w(label, 15, bold=True) * 0.95 + 22)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{BTN_H}" viewBox="0 0 {w} {BTN_H}" role="img" aria-label="{escape(label)}">
  <rect x="1" y="1" width="{w-2}" height="{BTN_H-2}" rx="{(BTN_H-2)/2}" fill="{fill}" stroke="{stroke}"/>
  {icon}
  <text x="46" y="27.5" font-family="{SANS}" font-size="15" font-weight="600" fill="{fg}">{escape(label)}</text>
</svg>
"""


# --------------------------------------------------------------------------- README
def picture(name, alt, responsive=True, width='width="100%"'):
    src = []
    if responsive:
        nb = f"(max-width: {NARROW_BELOW - 1}px)"
        src += [f'<source media="(prefers-color-scheme: dark) and {nb}" srcset="./assets/{name}-narrow-dark.svg" />',
                f'<source media="(prefers-color-scheme: light) and {nb}" srcset="./assets/{name}-narrow-light.svg" />']
        name = f"{name}-wide"
    src += [f'<source media="(prefers-color-scheme: dark)" srcset="./assets/{name}-dark.svg" />',
            f'<source media="(prefers-color-scheme: light)" srcset="./assets/{name}-light.svg" />']
    return ("<picture>\n  " + "\n  ".join(src) +
            f'\n  <img alt="{escape(alt)}" src="./assets/{name}-light.svg" {width} />\n</picture>')


def readme():
    mail = f"mailto:{EMAIL}?subject={quote('QA automation role')}"
    btn = lambda key, href, alt: (f'<a href="{href}"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/btn-{key}-dark.svg" />'
                                  f'<img alt="{alt}" src="./assets/btn-{key}-light.svg" height="{BTN_H}" /></picture></a>')
    repos = "\n\n".join(f'<a href="{r[2]}">\n{picture("repo-" + r[0], repo_title(r))}\n</a>' for r in REPOS)
    return f"""<!-- Generated by assets/build.py. Edit the content there and rerun it; changes made here are overwritten. -->
{picture("header", HEADER_TITLE)}

<p>{escape(INTRO, quote=False)}</p>

<p>
  {btn("linkedin", LINKEDIN, "Message me on LinkedIn")}
  {btn("email", mail, f"Email {EMAIL}")}
</p>

### How I work

{picture("habits", HABITS_TITLE)}

<p>{HABITS_PROOF}</p>

### Work you can open

{repos}

### Tools

{picture("tools", TOOLS_TITLE)}

### Right now

{picture("now", NOW_TITLE)}

<sub>Updated {UPDATED}.</sub>

---

<p>Hiring for QA automation or SDET? <a href="{LINKEDIN}"><b>Message me on LinkedIn</b></a>, or email <a href="{mail}">{EMAIL}</a>.</p>
"""


if __name__ == "__main__":
    cards = {"header": header, "habits": habits, "tools": tools, "now": now}
    written = []
    for theme, c in THEMES.items():
        files = {}
        for layout in ("wide", "narrow"):
            for name, fn in cards.items():
                files[f"{name}-{layout}"] = fn(c, layout)
            for r in REPOS:
                files[f"repo-{r[0]}-{layout}"] = repo(c, r, layout)
        for key in ("linkedin", "email"):
            files[f"btn-{key}"] = button(c, key)
        for name, body in files.items():
            (ASSETS / f"{name}-{theme}.svg").write_text(body, encoding="utf-8")
            written.append(f"{name}-{theme}.svg")
    README.write_text(readme(), encoding="utf-8")
    keep = set(written) | {"build.py", "greeting-si.path"}
    stale = sorted(p.name for p in ASSETS.iterdir() if p.name not in keep)
    print(f"wrote README.md and {len(written)} SVGs")
    if stale:
        print("no longer generated (delete them):", " ".join(stale))
