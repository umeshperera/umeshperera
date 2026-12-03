#!/usr/bin/env python3
"""Generates the README header card in dark and light variants.

Edit the content below, then run:  python3 assets/build.py
Outputs go to assets/header-*.svg (committed, so GitHub serves them from this repo).
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent
W, H = 850, 240

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Iowan Old Style', 'Palatino Linotype', 'Noto Serif', serif"
SINHALA = "'Noto Sans Sinhala', 'Iskoola Pota', 'Sinhala Sangam MN', 'Nirmala UI', " + SANS

# Warm paper and ink, one rust accent, one quiet green for "available".
THEMES = {
    "dark": dict(card="#1c1a17", border="#36312b", text="#ece4d8", muted="#9b9185",
                 faint="#2a2622", accent="#e08a57", ok="#9cb57a"),
    "light": dict(card="#fbf8f3", border="#e3dbcf", text="#2a2420", muted="#7a6e62",
                  faint="#efe8dd", accent="#b4531f", ok="#56733a"),
}

NAME = "Umesh Perera"
ROLE = "Senior QA Automation Engineer · ISTQB® Certified"
LINE = "I test software for a living, and try out new tools for fun."
EXPLORING = ["Playwright", "WebdriverIO", "LLM testing", "GitHub Actions", "AI-assisted QA"]

TITLE = (f"{NAME}, {ROLE.replace('®', '')}, Colombo, Sri Lanka. Open to opportunities. "
         f"Currently exploring {', '.join(EXPLORING)}.")

REDUCED = ("@media (prefers-reduced-motion: reduce) { * { animation: none !important; } "
           ".in { opacity: 1 !important; } .cursor { display: none; } .word { opacity: 0 !important; } .word:first-of-type { opacity: 1 !important; } }")


def header(c):
    role_x, role_y, role_w = 40, 162, 448   # forced width so the cursor lands in the same spot on every OS
    steps = len(ROLE)
    n = len(EXPLORING)
    per = 2.2                                 # seconds each word stays up
    cycle = per * n
    show = 100 / n                            # % of the cycle each word is visible

    words = "\n    ".join(
        f'<text class="word" style="animation-delay:{i * per:.1f}s" x="{W-52}" y="168" text-anchor="end" '
        f'font-family="{SERIF}" font-size="26" font-style="italic" fill="{c["text"]}">{escape(w)}</text>'
        for i, w in enumerate(EXPLORING))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
  <title id="t">{escape(TITLE)}</title>
  <defs>
    <clipPath id="type"><rect class="typing" x="{role_x}" y="{role_y-18}" width="{role_w + 4}" height="26"/></clipPath>
  </defs>
  <style>
    .typing {{ transform-box: fill-box; transform-origin: left; animation: type 2.2s steps({steps}) .4s both; }}
    .cursor {{ animation: move 2.2s steps({steps}) .4s both, blink 1.1s step-end 2.6s infinite; }}
    .in {{ opacity: 0; animation: fade .7s ease-out forwards; }}
    .word {{ opacity: 0; animation: word {cycle:.1f}s ease-in-out infinite; }}
    .dot {{ transform-box: fill-box; transform-origin: center; animation: ping 2.4s ease-out infinite; }}
    @keyframes type {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
    @keyframes move {{ from {{ transform: translateX(0); }} to {{ transform: translateX({role_w}px); }} }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @keyframes fade {{ from {{ opacity: 0; transform: translateY(5px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes word {{
      0% {{ opacity: 0; transform: translateY(6px); }}
      {show*0.15:.1f}%, {show*0.85:.1f}% {{ opacity: 1; transform: none; }}
      {show:.1f}%, 100% {{ opacity: 0; transform: translateY(-6px); }}
    }}
    @keyframes ping {{ from {{ transform: scale(1); opacity: .6; }} to {{ transform: scale(2.8); opacity: 0; }} }}
    {REDUCED}
  </style>

  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{c['card']}" stroke="{c['border']}"/>
  <rect x="40" y="0.5" width="56" height="3" fill="{c['accent']}"/>

  <text class="in" x="40" y="62" font-family="{SINHALA}" font-size="17" fill="{c['muted']}">ආයුබෝවන්, I'm</text>
  <text class="in" style="animation-delay:.12s" x="38" y="116" font-family="{SANS}" font-size="48" font-weight="800" letter-spacing="-1.2" fill="{c['text']}">{escape(NAME)}</text>

  <g clip-path="url(#type)">
    <text x="{role_x}" y="{role_y}" font-family="{MONO}" font-size="15" font-weight="600" fill="{c['accent']}" textLength="{role_w}" lengthAdjust="spacingAndGlyphs">{escape(ROLE)}</text>
  </g>
  <rect class="cursor" x="{role_x + 3}" y="{role_y-14}" width="8" height="18" fill="{c['accent']}"/>

  <text class="in" style="animation-delay:2.8s" x="40" y="200" font-family="{SANS}" font-size="15" fill="{c['muted']}">{escape(LINE)}</text>

  <!-- right column: availability + what I'm poking at -->
  <line x1="{W-250}" y1="44" x2="{W-250}" y2="{H-44}" stroke="{c['faint']}" stroke-width="1.5"/>

  <g class="in" style="animation-delay:.3s">
    <rect x="{W-234}" y="44" width="182" height="28" rx="14" fill="none" stroke="{c['ok']}" stroke-opacity=".55"/>
    <circle class="dot" cx="{W-216}" cy="58" r="4" fill="{c['ok']}"/>
    <circle cx="{W-216}" cy="58" r="4" fill="{c['ok']}"/>
    <text x="{W-204}" y="62.5" font-family="{SANS}" font-size="13" font-weight="600" fill="{c['ok']}">open to opportunities</text>
  </g>

  <text class="in" style="animation-delay:.5s" x="{W-52}" y="122" text-anchor="end" font-family="{MONO}" font-size="12" letter-spacing=".5" fill="{c['muted']}">currently exploring</text>
  <g>
    {words}
  </g>
  <text class="in" style="animation-delay:.6s" x="{W-52}" y="200" text-anchor="end" font-family="{MONO}" font-size="12" fill="{c['muted']}">Colombo, LK · UTC+05:30</text>
</svg>
"""


# --------------------------------------------------------------------------- shared bits
GAP = 14  # transparent space under each card so stacked cards don't touch


def svg(w, h, title, style, body):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {w} {h + GAP}" role="img" aria-labelledby="t">
  <title id="t">{escape(title)}</title>
  <style>
    .lbl {{ font-family: {MONO}; font-size: 12px; letter-spacing: .5px; }}
    .sm {{ font-family: {SANS}; font-size: 13px; }}
    .b {{ font-family: {SANS}; font-weight: 700; }}
    .in {{ opacity: 0; animation: fade .6s ease-out forwards; }}
    .dot {{ transform-box: fill-box; transform-origin: center; animation: ping 2.4s ease-out infinite; }}
    @keyframes fade {{ from {{ opacity: 0; transform: translateY(5px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes ping {{ from {{ transform: scale(1); opacity: .6; }} to {{ transform: scale(2.8); opacity: 0; }} }}
    {style}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} .in {{ opacity: 1 !important; }} .dot {{ opacity: 0; }} }}
  </style>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="{{card}}" stroke="{{border}}"/>
{body}
</svg>
"""


def frame(c, s):
    return s.replace("{card}", c["card"]).replace("{border}", c["border"])


def heading(c, x, y, text, right=None, w=W):
    out = f'<text x="{x}" y="{y}" class="lbl" fill="{c["muted"]}">{escape(text)}</text>'
    if right:
        out += f'<text x="{w-x}" y="{y}" class="lbl" text-anchor="end" fill="{c["muted"]}">{escape(right)}</text>'
    return out


def text_w(s, px=13, bold=False):
    """Rough width of sans text, good enough to size chips."""
    narrow = sum(ch in "iljtfrI .,·'" for ch in s)
    wide = sum(ch in "mwMWQOGD" for ch in s)
    per = px * (0.6 if bold else 0.56)
    return (len(s) - narrow - wide) * per + narrow * per * 0.55 + wide * per * 1.35


# --------------------------------------------------------------------------- now
NOW = [
    ("learning", "Playwright", "fast, modern", "web automation"),
    ("learning", "WebdriverIO", "WebDriver, the", "JavaScript way"),
    ("exploring", "AI in QA", "LLM tools, and", "testing LLM apps"),
    ("using", "GitHub Actions", "test suites that", "run on every push"),
    ("building", "Finance PWA", "a side project,", "private for now"),
]


def now(c):
    pad, gap, top = 24, 12, 50
    n = len(NOW)
    tw = (W - 2 * pad - gap * (n - 1)) / n
    th = 128
    h = top + th + pad
    parts = [heading(c, pad, 32, "right now", "updated Dec 2026")]
    for i, (state, name, d1, d2) in enumerate(NOW):
        x = pad + i * (tw + gap)
        live = state in ("learning", "exploring")
        col = c["accent"] if live else c["ok"]
        g = [f'<rect x="{x}" y="{top}" width="{tw}" height="{th}" rx="9" fill="{c["faint"]}" fill-opacity=".55" stroke="{c["border"]}"/>']
        if live:
            g.append(f'<circle class="dot" style="animation-delay:{i*.5}s" cx="{x+18}" cy="{top+22}" r="3.5" fill="{col}"/>')
        g.append(f'<circle cx="{x+18}" cy="{top+22}" r="3.5" fill="{col}"/>')
        g.append(f'<text x="{x+29}" y="{top+26}" class="lbl" fill="{col}">{state}</text>')
        g.append(f'<text x="{x+14}" y="{top+62}" class="b" font-size="17" fill="{c["text"]}">{escape(name)}</text>')
        g.append(f'<text x="{x+14}" y="{top+90}" class="sm" fill="{c["muted"]}">{escape(d1)}</text>')
        g.append(f'<text x="{x+14}" y="{top+108}" class="sm" fill="{c["muted"]}">{escape(d2)}</text>')
        parts.append(f'<g class="in" style="animation-delay:{i*.12:.2f}s">' + "".join(g) + "</g>")
    title = "Right now: " + "; ".join(f"{s} {n} ({a} {b})" for s, n, a, b in NOW)
    return frame(c, svg(W, h, title, "", "  " + "\n  ".join(parts)))


# --------------------------------------------------------------------------- tools
TOOLS = [
    ("day to day", False, ["Java", "Maven", "Selenium", "Selenide", "Cucumber", "JUnit", "Appium", "Postman",
                           "Jenkins", "Git", "JavaScript", "TypeScript", "MySQL", "SQL Server", "SQLite"]),
    ("picking up", True, ["Playwright", "WebdriverIO", "GitHub Actions", "LLM tooling"]),
]


def tools(c):
    pad, lab_w, ch, rgap, cgap = 24, 118, 30, 10, 8
    x0, xmax = pad + lab_w, W - pad
    y = 26
    parts = []
    for label, new, items in TOOLS:
        parts.append(f'<text x="{pad}" y="{y+20}" class="lbl" fill="{c["accent"] if new else c["muted"]}">{label}</text>')
        x = x0
        for t in items:
            w = text_w(t) + (40 if new else 26)
            if x + w > xmax:
                x, y = x0, y + ch + rgap
            if new:
                parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{ch}" rx="15" fill="{c["accent"]}" fill-opacity=".10" stroke="{c["accent"]}" stroke-opacity=".6" stroke-dasharray="4 3"/>')
                parts.append(f'<circle cx="{x+15}" cy="{y+ch/2}" r="3" fill="{c["accent"]}"/>')
                parts.append(f'<text x="{x+26}" y="{y+19.5}" class="sm" font-weight="600" fill="{c["accent"]}">{escape(t)}</text>')
            else:
                parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{ch}" rx="15" fill="{c["faint"]}" stroke="{c["border"]}"/>')
                parts.append(f'<text x="{x+13}" y="{y+19.5}" class="sm" fill="{c["text"]}">{escape(t)}</text>')
            x += w + cgap
        y += ch + rgap + 14
    h = y - 14 - rgap + pad
    title = "Tools. " + " ".join(f"{l.capitalize()}: {', '.join(i)}." for l, _, i in TOOLS)
    return frame(c, svg(W, h, title, "", "  " + "\n  ".join(parts)))


# --------------------------------------------------------------------------- repo cards
REPOS = {
    "sausedemo": ("SauseDemoAutomation", "Java", "#b07219",
                  ["Selenium framework in Java with JUnit 5", "and Page Object Model, running in CI."],
                  ["JUnit 5", "POM", "GitHub Actions"]),
    "selenide": ("automation-selenide-web-template", "Java", "#b07219",
                 ["Selenide + Cucumber + JUnit starter, so", "tests can be written as plain Gherkin."],
                 ["Selenide", "Cucumber", "BDD"]),
}
RW, RH = 420, 150


def repo(c, key):
    name, lang, lc, desc, tags = REPOS[key]
    book = ("M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.25.25 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z")
    p = [f'<path transform="translate(22 22)" d="{book}" fill="{c["muted"]}"/>',
         f'<text x="46" y="35" class="b" font-size="15" fill="{c["accent"]}">{escape(name)}</text>',
         f'<text x="{RW-22}" y="35" class="lbl" text-anchor="end" fill="{c["muted"]}">↗</text>']
    for i, line in enumerate(desc):
        p.append(f'<text x="22" y="{66 + i*19}" class="sm" fill="{c["muted"]}">{escape(line)}</text>')
    p.append(f'<circle cx="28" cy="{RH-27}" r="5" fill="{lc}"/>')
    p.append(f'<text x="40" y="{RH-22.5}" class="sm" fill="{c["text"]}">{lang}</text>')
    x = 40 + text_w(lang) + 16
    for t in tags:
        w = text_w(t, 12) + 22
        p.append(f'<rect x="{x}" y="{RH-38}" width="{w}" height="22" rx="11" fill="{c["faint"]}"/>')
        p.append(f'<text x="{x+11}" y="{RH-22.5}" font-family="{SANS}" font-size="12" fill="{c["muted"]}">{escape(t)}</text>')
        x += w + 6
    title = f"{name}: {' '.join(desc)} {lang}. {', '.join(tags)}."
    return frame(c, svg(RW, RH, title, "", "  " + "\n  ".join(p)))


# --------------------------------------------------------------------------- how I work
HABITS = [
    ("3×", "the same manual check,", "and it gets automated"),
    ("0 retries", "a flaky test is a bug,", "not bad luck"),
    ("+ video", "steps, logs and a recording", "in every bug report"),
]


def habits(c):
    pad, gap, top = 24, 12, 50
    n = len(HABITS)
    tw = (W - 2 * pad - gap * (n - 1)) / n
    th = 110
    h = top + th + pad
    parts = [heading(c, pad, 32, "how I work")]
    for i, (big, a, b) in enumerate(HABITS):
        x = pad + i * (tw + gap)
        parts.append(f'<g class="in" style="animation-delay:{i*.15:.2f}s">'
                     f'<rect x="{x}" y="{top}" width="{tw}" height="{th}" rx="9" fill="{c["faint"]}" fill-opacity=".55" stroke="{c["border"]}"/>'
                     f'<rect x="{x+16}" y="{top}" width="28" height="3" fill="{c["accent"]}"/>'
                     f'<text x="{x+16}" y="{top+44}" font-family="{SERIF}" font-style="italic" font-size="28" fill="{c["accent"]}">{escape(big)}</text>'
                     f'<text x="{x+16}" y="{top+73}" class="sm" fill="{c["text"]}">{escape(a)}</text>'
                     f'<text x="{x+16}" y="{top+92}" class="sm" fill="{c["muted"]}">{escape(b)}</text></g>')
    title = "How I work. " + " ".join(f"{b}: {x} {y}." for b, x, y in HABITS)
    return frame(c, svg(W, h, title, "", "  " + "\n  ".join(parts)))


# --------------------------------------------------------------------------- buttons
BTN_H = 44
BUTTONS = {
    "email": "Email me", "linkedin": "LinkedIn", "hire": "Open to opportunities",
}


def button(c, key):
    label = BUTTONS[key]
    if key == "email":
        icon = (f'<rect x="18" y="15" width="18" height="14" rx="2.5" fill="none" stroke="{c["card"]}" stroke-width="1.8"/>'
                f'<path d="M19 17 l8 6 l8 -6" fill="none" stroke="{c["card"]}" stroke-width="1.8" stroke-linejoin="round"/>')
        fill, fg, stroke = c["accent"], c["card"], "none"
    elif key == "linkedin":
        icon = (f'<rect x="18" y="13" width="18" height="18" rx="4" fill="{c["text"]}"/>'
                f'<text x="27" y="26.5" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="800" fill="{c["card"]}">in</text>')
        fill, fg, stroke = c["card"], c["text"], c["border"]
    else:
        icon = (f'<circle class="dot" cx="26" cy="22" r="4" fill="{c["ok"]}"/><circle cx="26" cy="22" r="4" fill="{c["ok"]}"/>')
        fill, fg, stroke = c["card"], c["ok"], c["ok"]
    tx = 44 if key != "hire" else 38
    w = round(tx + text_w(label, 14, bold=True) * 0.93 + (30 if key == "hire" else 20))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{BTN_H}" viewBox="0 0 {w} {BTN_H}" role="img" aria-label="{escape(label)}">
  <style>
    .dot {{ transform-box: fill-box; transform-origin: center; animation: ping 2.4s ease-out infinite; }}
    @keyframes ping {{ from {{ transform: scale(1); opacity: .6; }} to {{ transform: scale(2.6); opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .dot {{ animation: none; opacity: 0; }} }}
  </style>
  <rect x="1" y="1" width="{w-2}" height="{BTN_H-2}" rx="{(BTN_H-2)/2}" fill="{fill}" stroke="{stroke}" stroke-opacity=".7"/>
  {icon}
  <text x="{tx}" y="27" font-family="{SANS}" font-size="14" font-weight="600" fill="{fg}">{escape(label)}</text>
</svg>
"""


if __name__ == "__main__":
    for theme, c in THEMES.items():
        files = {"header": header(c), "now": now(c), "tools": tools(c), "habits": habits(c)}
        for k in REPOS:
            files[f"repo-{k}"] = repo(c, k)
        for k in BUTTONS:
            files[f"btn-{k}"] = button(c, k)
        for name, body in files.items():
            (OUT / f"{name}-{theme}.svg").write_text(body, encoding="utf-8")
            print("wrote", f"assets/{name}-{theme}.svg")
