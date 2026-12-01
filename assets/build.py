#!/usr/bin/env python3
"""Generates the README's SVG cards in dark and light variants.

Edit the content below, then run:  python3 assets/build.py
Outputs go to assets/*.svg (committed, so GitHub serves them from this repo).
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent
W = 850

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
SINHALA = "'Noto Sans Sinhala', 'Iskoola Pota', 'Sinhala Sangam MN', 'Nirmala UI', " + SANS

THEMES = {
    "dark": dict(bg="#0d1117", card="#161b22", inset="#0d1117", border="#30363d",
                 text="#e6edf3", muted="#8b949e", faint="#21262d",
                 green="#3fb950", amber="#d29922", blue="#58a6ff", purple="#bc8cff",
                 pink="#f778ba", red="#f85149"),
    "light": dict(bg="#ffffff", card="#f6f8fa", inset="#ffffff", border="#d0d7de",
                  text="#1f2328", muted="#656d76", faint="#eaeef2",
                  green="#1a7f37", amber="#9a6700", blue="#0969da", purple="#8250df",
                  pink="#bf3989", red="#cf222e"),
}

REDUCED = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } .in { opacity: 1 !important; } }"


def chrome(c, h, title):
    """Rounded window with traffic lights and a centred title."""
    return f"""
  <rect x="0.5" y="0.5" width="{W-1}" height="{h-1}" rx="14" fill="{c['card']}" stroke="{c['border']}"/>
  <circle cx="22" cy="19" r="6" fill="#ff5f57"/><circle cx="42" cy="19" r="6" fill="#febc2e"/><circle cx="62" cy="19" r="6" fill="#28c840"/>
  <text x="{W/2}" y="23.5" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{c['muted']}">{escape(title)}</text>
  <line x1="1" y1="38" x2="{W-1}" y2="38" stroke="{c['border']}"/>"""


# --------------------------------------------------------------------------- header
def header(c):
    h = 250
    role = "QA Automation Engineer · ISTQB® Certified"
    role_w = 430          # forced width (textLength) so the cursor lands in the same spot on every OS
    role_x = 36 + 98      # after the "$ whoami → " prefix, which is also fixed-width
    steps = len(role)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {W} {h}" role="img" aria-labelledby="t">
  <title id="t">Umesh Perera, QA Automation Engineer, ISTQB Certified. I break things for a living, so your users don't have to.</title>
  <defs>
    <linearGradient id="name" x1="0" x2="1" y1="0" y2="0">
      <stop offset="0" stop-color="{c['green']}"/><stop offset="0.55" stop-color="{c['blue']}"/><stop offset="1" stop-color="{c['purple']}"/>
    </linearGradient>
    <pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{c['faint']}"/></pattern>
    <clipPath id="type"><rect class="typing" x="{role_x}" y="150" width="{role_w + 4}" height="30"/></clipPath>
    <clipPath id="win"><rect x="1" y="39" width="{W-2}" height="{h-40}" rx="13"/></clipPath>
  </defs>
  <style>
    .typing {{ transform-box: fill-box; transform-origin: left; animation: type 2.4s steps({steps}) .5s both; }}
    .cursor {{ animation: move 2.4s steps({steps}) .5s both, blink 1s step-end 2.9s infinite; }}
    .in {{ opacity: 0; animation: fade .8s ease-out forwards; }}
    .legs {{ transform-box: fill-box; transform-origin: center; animation: wiggle .35s ease-in-out infinite alternate; }}
    .lens {{ animation: hunt 6s ease-in-out infinite; }}
    .ping {{ transform-box: fill-box; transform-origin: center; animation: ping 2s ease-out infinite; }}
    @keyframes type {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
    @keyframes move {{ from {{ transform: translateX(0); }} to {{ transform: translateX({role_w}px); }} }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @keyframes fade {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes wiggle {{ from {{ transform: rotate(-4deg); }} to {{ transform: rotate(4deg); }} }}
    @keyframes hunt {{
      0%, 100% {{ transform: translate(-46px, -30px); }}
      30% {{ transform: translate(40px, -18px); }}
      55%, 70% {{ transform: translate(0, 0); }}
      85% {{ transform: translate(-30px, 34px); }}
    }}
    @keyframes ping {{ from {{ transform: scale(.6); opacity: .9; }} to {{ transform: scale(2.2); opacity: 0; }} }}
    {REDUCED}
  </style>
{chrome(c, h, "qa@colombo: ~/umesh-perera")}
  <rect x="1" y="39" width="{W-2}" height="{h-40}" fill="url(#dots)" clip-path="url(#win)"/>

  <text class="in" x="36" y="80" font-family="{SINHALA}" font-size="19" fill="{c['muted']}">ආයුබෝවන් 👋  hello, I'm</text>
  <text class="in" style="animation-delay:.15s" x="34" y="134" font-family="{SANS}" font-size="50" font-weight="800" letter-spacing="-1" fill="url(#name)">Umesh Perera</text>

  <text x="36" y="171" font-family="{MONO}" font-size="16" fill="{c['green']}" textLength="90" lengthAdjust="spacingAndGlyphs">$ whoami →</text>
  <g clip-path="url(#type)">
    <text x="{role_x}" y="171" font-family="{MONO}" font-size="16" font-weight="600" fill="{c['text']}" textLength="{role_w}" lengthAdjust="spacingAndGlyphs">{escape(role)}</text>
  </g>
  <rect class="cursor" x="{role_x + 3}" y="156" width="9" height="19" fill="{c['green']}"/>

  <text class="in" style="animation-delay:3s" x="36" y="211" font-family="{SANS}" font-size="15" font-style="italic" fill="{c['muted']}">I break things for a living, so your users don't have to.</text>

  <!-- the bug hunt -->
  <g transform="translate(722 140)">
    <circle class="ping" r="22" fill="none" stroke="{c['red']}" stroke-width="2"/>
    <g>
      <g class="legs" stroke="{c['text']}" stroke-width="3" stroke-linecap="round" fill="none">
        <path d="M-13 -6 L-26 -14 M-14 4 L-28 4 M-13 13 L-25 22"/>
        <path d="M13 -6 L26 -14 M14 4 L28 4 M13 13 L25 22"/>
      </g>
      <path d="M-5 -22 Q-9 -32 -15 -34 M5 -22 Q9 -32 15 -34" stroke="{c['text']}" stroke-width="2.5" stroke-linecap="round" fill="none"/>
      <circle cy="-17" r="9" fill="{c['text']}"/>
      <ellipse cy="5" rx="16" ry="20" fill="{c['red']}"/>
      <line y1="-14" y2="24" stroke="{c['card']}" stroke-width="2"/>
      <circle cx="-7" cy="0" r="3.2" fill="{c['card']}"/><circle cx="7" cy="9" r="3.2" fill="{c['card']}"/><circle cx="-6" cy="14" r="2.4" fill="{c['card']}"/>
    </g>
    <g class="lens">
      <line x1="30" y1="30" x2="54" y2="54" stroke="{c['muted']}" stroke-width="9" stroke-linecap="round"/>
      <circle r="42" fill="{c['blue']}" fill-opacity=".10" stroke="{c['text']}" stroke-width="5"/>
      <path d="M-24 -18 A30 30 0 0 1 -6 -30" stroke="{c['text']}" stroke-opacity=".5" stroke-width="3" stroke-linecap="round" fill="none"/>
    </g>
  </g>
  <g class="in" style="animation-delay:3.4s" font-family="{MONO}" font-size="12">
    <rect x="652" y="206" width="146" height="24" rx="12" fill="{c['green']}" fill-opacity=".15" stroke="{c['green']}" stroke-opacity=".5"/>
    <text x="725" y="222" text-anchor="middle" fill="{c['green']}" textLength="118" lengthAdjust="spacingAndGlyphs">✓ bug reproduced</text>
  </g>
</svg>
"""


# --------------------------------------------------------------------------- test run
TESTS = [
    ("pass", "isQaAutomationEngineer()", "PASSED"),
    ("pass", "isIstqbCertified()", "PASSED"),
    ("pass", "automatesWebWithSeleniumAndSelenide()", "PASSED"),
    ("pass", "automatesMobileWithAppium()", "PASSED"),
    ("pass", "writesBddScenariosInCucumber()", "PASSED"),
    ("pass", "catchesTheBugYouSwearDoesNotExist()", "PASSED"),
    ("flaky", "worksOnMyMachine()", "FLAKY · passed on rerun"),
    ("run", "learnsPlaywrightAndCypress()", "still running…"),
]


def icon(kind, c, x, y):
    if kind == "pass":
        return (f'<circle cx="{x}" cy="{y}" r="8" fill="{c["green"]}" fill-opacity=".18"/>'
                f'<path d="M{x-4} {y} l3 3 l5.5 -6" stroke="{c["green"]}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    if kind == "flaky":
        return (f'<path d="M{x} {y-8} L{x+8.5} {y+7} L{x-8.5} {y+7} Z" fill="{c["amber"]}" fill-opacity=".2" stroke="{c["amber"]}" stroke-width="1.6" stroke-linejoin="round"/>'
                f'<line x1="{x}" y1="{y-3}" x2="{x}" y2="{y+1.5}" stroke="{c["amber"]}" stroke-width="2" stroke-linecap="round"/>'
                f'<circle cx="{x}" cy="{y+4.3}" r="1.1" fill="{c["amber"]}"/>')
    return (f'<circle cx="{x}" cy="{y}" r="7" fill="none" stroke="{c["blue"]}" stroke-opacity=".25" stroke-width="2.2"/>'
            f'<path class="spin" d="M{x} {y-7} A7 7 0 0 1 {x+7} {y}" stroke="{c["blue"]}" stroke-width="2.2" fill="none" stroke-linecap="round"/>')


def testrun(c):
    lh = 25
    y0 = 74
    h = y0 + lh * (len(TESTS) + 7) + 6
    cmd = "mvn test -Dtest=UmeshPerera -Dsurefire.rerunFailingTestsCount=2"
    cmd_w = 520
    color = {"pass": c["green"], "flaky": c["amber"], "run": c["blue"]}
    out = []
    t = 2.3  # seconds: when output starts appearing

    def line(y, body, delay):
        out.append(f'  <g class="in" style="animation-delay:{delay:.2f}s">{body}</g>')

    y = y0
    y += lh * 1.6
    line(y, f'<text x="32" y="{y}" fill="{c["blue"]}" font-weight="700">[INFO]</text>'
            f'<text x="92" y="{y}" fill="{c["text"]}">Running <tspan fill="{c["muted"]}">com.github.umeshperera.</tspan>ProfileTest</text>', t)
    y += lh * 1.4
    for i, (kind, name, status) in enumerate(TESTS):
        d = t + 0.4 + i * 0.32
        line(y, f'{icon(kind, c, 48, y - 5)}'
                f'<text x="66" y="{y}" fill="{c["text"]}">{escape(name)}</text>'
                f'<text x="{W-32}" y="{y}" text-anchor="end" fill="{color[kind]}" font-weight="600">{escape(status)}</text>', d)
        y += lh
    d = t + 0.4 + len(TESTS) * 0.32 + 0.3
    y += lh * 0.5
    line(y, f'<text x="32" y="{y}" fill="{c["amber"]}" font-weight="700">[WARNING]</text>'
            f'<text x="116" y="{y}" fill="{c["text"]}">Tests run: 8, Failures: 0, Errors: 0, Skipped: 0, <tspan fill="{c["amber"]}">Flakes: 1</tspan></text>', d)
    y += lh * 1.3
    line(y, f'<text x="32" y="{y}" fill="{c["blue"]}" font-weight="700">[INFO]</text>'
            f'<rect x="88" y="{y-16}" width="126" height="22" rx="5" fill="{c["green"]}"/>'
            f'<text x="151" y="{y}" text-anchor="middle" fill="{c["card"]}" font-weight="800" textLength="106" lengthAdjust="spacingAndGlyphs">BUILD SUCCESS</text>'
            f'<text x="226" y="{y}" fill="{c["muted"]}" font-style="italic">(the flaky one is under investigation, as always)</text>', d + 0.4)
    y += lh * 1.5
    line(y, f'<text x="32" y="{y}" fill="{c["green"]}" font-weight="700">➜</text>'
            f'<text x="52" y="{y}" fill="{c["blue"]}">~/profile</text>'
            f'<rect class="blink" x="140" y="{y-14}" width="9" height="18" fill="{c["green"]}"/>', d + 0.8)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {W} {h}" role="img" aria-labelledby="t">
  <title id="t">mvn test run of UmeshPerera: 6 tests pass, worksOnMyMachine is flaky but passed on rerun, learnsPlaywrightAndCypress is still running. BUILD SUCCESS.</title>
  <defs><clipPath id="type"><rect class="typing" x="150" y="{y0-18}" width="{cmd_w + 4}" height="26"/></clipPath></defs>
  <style>
    text {{ font-family: {MONO}; font-size: 14px; }}
    .typing {{ transform-box: fill-box; transform-origin: left; animation: type 1.6s steps({len(cmd)}) .4s both; }}
    .in {{ opacity: 0; animation: fade .35s ease-out forwards; }}
    .spin {{ transform-box: view-box; transform-origin: 48px {y0 + lh * 3 + lh * 7 - 5}px; animation: spin 1s linear infinite; }}
    .blink {{ animation: blink 1s step-end infinite; }}
    @keyframes type {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
    @keyframes fade {{ from {{ opacity: 0; transform: translateX(-6px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    {REDUCED}
  </style>
{chrome(c, h, "umesh@qa: ~/profile — mvn")}
  <text x="32" y="{y0}" fill="{c['green']}" font-weight="700">➜</text>
  <text x="52" y="{y0}" fill="{c['blue']}" textLength="86" lengthAdjust="spacingAndGlyphs">~/profile</text>
  <g clip-path="url(#type)"><text x="150" y="{y0}" fill="{c['text']}" textLength="{cmd_w}" lengthAdjust="spacingAndGlyphs">{escape(cmd)}</text></g>
{chr(10).join(out)}
</svg>
"""


# --------------------------------------------------------------------------- stack
# Four cards per row; rows are sized to their tallest card, so group similar sizes together.
STACK = [
    ("web", "green", [("Java", "#f89820"), ("Maven", "#c71a36"), ("Selenium", "#43b02a"), ("Selenide", "#3aa57a")]),
    ("data", "blue", [("MySQL", "#4479a1"), ("SQL Server", "#cc2927"), ("SQLite", "#0f80cc")]),
    ("scripting", "amber", [("JavaScript", "#e6c619"), ("TypeScript", "#3178c6")]),
    ("learning", "pink", [("Playwright", "#2ead33"), ("Cypress", "#69d3a7")]),
    ("bdd", "green", [("Cucumber", "#23d96c"), ("JUnit", "#25a162")]),
    ("ci", "red", [("Jenkins", "#d24939"), ("Git", "#f05032")]),
    ("mobile", "purple", [("Appium", "#8a4fd8")]),
    ("api", "amber", [("Postman", "#ff6c37")]),
]


def stack(c):
    pad, gap, cols = 24, 14, 4
    cw = (W - 2 * pad - gap * (cols - 1)) / cols
    row_h, head, ch = 32, 46, 28
    top = 58

    def slots(name, items):  # learning card also holds a progress bar (~2 slots)
        return len(items) + (2 if name == "learning" else 0)

    rows = [STACK[r:r + cols] for r in range(0, len(STACK), cols)]
    heights = [head + max(slots(n, it) for n, _, it in row) * row_h + 8 for row in rows]
    h = top + sum(heights) + gap * (len(rows) - 1) + pad
    parts = []
    for i, (name, accent, items) in enumerate(STACK):
        r = i // cols
        card_h = heights[r]
        x = pad + (i % cols) * (cw + gap)
        y = top + sum(heights[:r]) + r * gap
        a = c[accent]
        learning = name == "learning"
        parts.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{card_h}" rx="10" fill="{c["inset"]}" stroke="{c["border"]}"/>')
        parts.append(f'<rect x="{x+14}" y="{y}" width="{cw-28}" height="3" rx="1.5" fill="{a}"/>')
        parts.append(f'<text x="{x+14}" y="{y+29}" class="h" fill="{c["text"]}"><tspan fill="{a}">stack.</tspan>{name}</text>')
        tag = "wip" if learning else f"{len(items)}"
        parts.append(f'<text x="{x+cw-14}" y="{y+29}" class="m" text-anchor="end" fill="{c["muted"]}">{tag}</text>')
        for j, (tool, col) in enumerate(items):
            ty = y + head + j * row_h
            parts.append(f'<rect x="{x+10}" y="{ty}" width="{cw-20}" height="{ch}" rx="7" fill="{c["card"]}" stroke="{c["border"]}"/>')
            if learning:
                parts.append(f'<circle class="pulse" style="animation-delay:{j*0.6}s" cx="{x+24}" cy="{ty+ch/2}" r="5" fill="{col}"/>')
            parts.append(f'<circle cx="{x+24}" cy="{ty+ch/2}" r="5" fill="{col}"/>')
            parts.append(f'<text x="{x+38}" y="{ty+18.5}" class="t" fill="{c["text"]}">{escape(tool)}</text>')
        if learning:
            ty = y + head + 2 * row_h + 10
            parts.append(f'<text x="{x+cw/2}" y="{ty+14}" class="m" text-anchor="middle" fill="{c["muted"]}">⏳ in progress</text>')
            parts.append(f'<rect x="{x+20}" y="{ty+26}" width="{cw-40}" height="6" rx="3" fill="{c["faint"]}"/>')
            parts.append(f'<rect class="bar" x="{x+20}" y="{ty+26}" width="{cw-40}" height="6" rx="3" fill="{a}"/>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {W} {h}" role="img" aria-labelledby="t">
  <title id="t">Tech stack. Web: Java, Maven, Selenium, Selenide. Mobile: Appium. BDD: Cucumber, JUnit. API: Postman. CI: Jenkins, Git. Data: MySQL, SQL Server, SQLite. Scripting: JavaScript, TypeScript. Currently learning: Playwright, Cypress.</title>
  <style>
    .h {{ font-family: {MONO}; font-size: 14px; font-weight: 700; }}
    .m {{ font-family: {MONO}; font-size: 12px; }}
    .t {{ font-family: {SANS}; font-size: 14px; font-weight: 500; }}
    .pulse {{ transform-box: fill-box; transform-origin: center; animation: pulse 1.6s ease-out infinite; }}
    .bar {{ transform-box: fill-box; transform-origin: left; animation: bar 4s ease-in-out infinite alternate; }}
    @keyframes pulse {{ from {{ transform: scale(1); opacity: .7; }} to {{ transform: scale(2.6); opacity: 0; }} }}
    @keyframes bar {{ from {{ transform: scaleX(.2); }} to {{ transform: scaleX(.75); }} }}
    {REDUCED}
  </style>
{chrome(c, h, "~/profile/stack.properties")}
  {chr(10).join('  ' + p for p in parts)}
</svg>
"""


if __name__ == "__main__":
    for theme, c in THEMES.items():
        for name, fn in (("header", header), ("test-run", testrun), ("stack", stack)):
            (OUT / f"{name}-{theme}.svg").write_text(fn(c), encoding="utf-8")
            print("wrote", f"assets/{name}-{theme}.svg")
