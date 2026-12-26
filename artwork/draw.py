"""Draws the images in ../assets that the profile README uses. See HOW-TO.txt."""
from pathlib import Path
from xml.sax.saxutils import escape

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
W = 846  # width of the README column on GitHub

# ---------------------------------------------------------------- the wording
# *Stars* mark the dark words; everything else is grey.
# {browser} {phone} {plug} {sea} place a drawing in the line.
SENTENCE = [
    "I’m *Umesh Perera*, a *senior*",
    "*QA automation engineer.*",
    "I test {browser} *websites*, {phone} *apps*",
    "and {plug} *APIs* from *Colombo*. {sea}",
    "*4+ years* in, *ISTQB certified*,",
    "and *open to QA and SDET roles.*",
]
TOOLS = [
    ("browser", "*Selenium, Selenide, Cucumber, JUnit*"),
    ("phone", "*Appium*"),
    ("plug", "*Postman*"),
    ("loop", "*GitHub Actions, Jenkins, Maven, Git*"),
    ("code", "*Java, JavaScript, TypeScript, SQL*"),
    ("sprout", "Learning  *Maestro, Playwright*"),
]
PROJECTS_HEADING = "*Things* I’ve *built*"
# file name, drawing, title, is it a link, three lines
PROJECTS = [
    ("project-saucedemo", "shop", "SauseDemoAutomation", True,
     ["*Tests a shop* on every push,", "then *publishes the report.*", "Selenium and JUnit 5"]),
    ("project-selenide", "sheet", "Selenide web template", True,
     ["For testers *who don’t code.*", "Tests in *plain English,*", "locators in a *spreadsheet.*"]),
    ("project-fintrack", "piggy", "FinTrack", False,
     ["A *personal finance app* in", "*English and Sinhala.*", "React and Supabase, private"]),
]
BUTTONS = {"linkedin": "LinkedIn", "email": "Email me"}
FOOTER = ["Got something", "to test?"]
# file name, label, shorter label for phones, where the two buttons share one row
FOOTER_BUTTONS = [("footer-linkedin", "Message me on LinkedIn", "LinkedIn"), ("footer-email", "Send me an email", "Email me")]

# ---------------------------------------------------------------- the colours
BLUE, YELLOW, RED, GREEN, BLACK, WHITE = "#2F54EB", "#FFC02E", "#F2603C", "#1E9E6A", "#15181D", "#fff"
THEMES = {
    "light": dict(ink=BLACK, grey="#737B86", link=BLUE, button=BLUE, blue=BLUE, yellow=YELLOW, red=RED,
                  leaf=GREEN, leaf2="#7BD6A8"),
    "dark": dict(ink="#F3F5F7", grey="#8E98A4", link="#8BA2FF", button="#3F63F0", blue="#5B7CFF", yellow="#FFC845",
                 red="#FF7855", leaf="#35C088", leaf2="#8FE3BB"),
}

# ---------------------------------------------------------------- shapes and text
def rect(x, y, w, h, fill, r=0, extra=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{fill}" {extra}/>'

def path(d, fill="none", stroke=None, w=0):
    line = f' stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{fill}"{line}/>'

def circle(x, y, r, fill):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}"/>'

_face = hb.Face(hb.Blob.from_file_path(str(HERE / "SchibstedGrotesk.ttf")))
_fonts = {}

def _shape(s, weight):
    if weight not in _fonts:
        _fonts[weight] = hb.Font(_face)
        _fonts[weight].set_variations({"wght": weight})
    buf = hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(_fonts[weight], buf, {"kern": True, "liga": True})
    return _fonts[weight], buf

def width(s, size, weight, track=0):
    _, buf = _shape(s, weight)
    return sum(p.x_advance * size / _face.upem + track * size for p in buf.glyph_positions)

def text(x, y, s, size, weight, fill, track=0, anchor="start"):
    """Text as outlines, so that it looks the same on every device."""
    font, buf = _shape(s, weight)
    k = size / _face.upem
    if anchor == "middle":
        x -= width(s, size, weight, track) / 2
    d = ""
    for glyph, p in zip(buf.glyph_infos, buf.glyph_positions):
        pen = SVGPathPen(None, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        font.draw_glyph_with_pen(glyph.codepoint, TransformPen(pen, (k, 0, 0, -k, x + p.x_offset * k, y - p.y_offset * k)))
        d += pen.getCommands()
        x += p.x_advance * k + track * size
    return f'<path fill="{fill}" d="{d}"/>'

def two_tone(x, y, line, size, track, t, icons=None):
    """One line of *dark* and grey words, with {drawings}. Returns the svg and where the line ends."""
    out = ""
    gap = width("n n", size, 600, track) - width("nn", size, 600, track)
    for i, part in enumerate(line.split("*")):
        weight, fill = (600, t["ink"]) if i % 2 else (500, t["grey"])
        while part:
            if part[0] == " ":
                x, part = x + gap, part[1:]
            elif part[0] == "{":
                name, part = part[1:].split("}", 1)
                drawing, w = icons[name](t)
                out += f'<g transform="translate({x:g},{y:g})">{drawing}</g>'
                x += w
            else:
                stop = part.find("{") if "{" in part else len(part)
                words = part[:stop]
                run = words.rstrip(" ")
                out += text(x, y, run, size, weight, fill, track)
                x += width(run, size, weight, track)
                part = words[len(run):] + part[stop:]
    return out, x

def save(name, w, h, body, label):
    (ASSETS / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(label)}">{body}</svg>\n', encoding="utf-8")

def check(name, right):
    if right > W:
        print(f"  {name}: a line is {right - W:.0f} too wide. Shorten it or move a word to the next line.")

def plain(s):
    return " ".join(s.replace("*", "").split())

# ---------------------------------------------------------------- small drawings (drawing, width)
def browser(t):
    return (rect(0, -50, 82, 60, t["blue"], 9) + rect(6, -34, 70, 38, WHITE, 4) + circle(11, -42, 3, WHITE)
            + circle(20, -42, 3, WHITE) + rect(12, -28, 28, 26, t["yellow"], 3) + rect(46, -27, 24, 5, t["blue"], 2.5)
            + rect(46, -17, 24, 5, "#DCE4FF", 2.5) + rect(46, -7, 15, 5, "#DCE4FF", 2.5)), 82

def phone(t):
    return (rect(0, -52, 38, 64, t["red"], 9) + rect(4, -45, 30, 48, WHITE, 4) + rect(8, -40, 22, 18, t["yellow"], 3)
            + rect(8, -18, 22, 5, "#FFD3C6", 2.5) + rect(8, -9, 14, 5, "#FFD3C6", 2.5) + rect(14, 6, 10, 2.6, WHITE, 1.3)), 38

def plug(t):
    return (path("M0,-20 H14", stroke=t["blue"], w=7)
            + path("M12,-42 H30 A6,6 0 0 1 36,-36 V-4 A6,6 0 0 1 30,2 H26 A22,22 0 0 1 12,-42 Z", t["blue"])
            + rect(36, -33, 13, 7, t["ink"], 2) + rect(36, -14, 13, 7, t["ink"], 2)
            + path("M56,-42 H70 A22,22 0 0 1 70,2 H56 A5,5 0 0 1 51,-3 V-37 A5,5 0 0 1 56,-42 Z", t["yellow"])
            + path("M91,-20 H104", stroke=t["yellow"], w=7)), 106

def sea(t):
    return ('<clipPath id="sea"><rect x="0" y="-50" width="104" height="60" rx="30"/></clipPath><g clip-path="url(#sea)">'
            + rect(0, -50, 104, 60, "#FFE3A0") + circle(62, -18, 17, t["red"]) + rect(0, -17, 104, 30, t["blue"])
            + path("M-4,-6 q9,-7 18,0" + " t18,0" * 5, stroke=WHITE, w=3.4)
            + path("M-10,3 q9,-7 18,0" + " t18,0" * 6, stroke="#9DB2FF", w=3.4) + "</g>"), 104

def loop(t):
    return ('<g transform="translate(16,0)">'
            + path("M30,-20 C44,-46 72,-40 72,-20 S44,6 30,-20 S-12,-40 -12,-20 S16,6 30,-20", stroke=t["blue"], w=9)
            + circle(72, -20, 9, t["yellow"]) + "</g>"), 98

def code(t):
    return (path("M18,-38 L0,-19 L18,0", stroke=t["red"], w=9) + path("M58,-38 L76,-19 L58,0", stroke=t["red"], w=9)
            + path("M45,-42 L31,4", stroke=t["ink"], w=8)), 76

def sprout(t):
    return (path("M28,8 V-18", stroke=t["leaf"], w=7) + path("M28,-14 C6,-14 0,-28 0,-42 C20,-42 28,-32 28,-14 Z", t["leaf"])
            + path("M28,-20 C28,-40 42,-48 60,-48 C60,-28 48,-20 28,-20 Z", t["leaf2"])), 60

ICONS = dict(browser=browser, phone=phone, plug=plug, sea=sea, loop=loop, code=code, sprout=sprout)

# ---------------------------------------------------------------- project drawings (264 x 236)
def shop():
    page = (rect(0, 0, 264, 236, BLUE) + rect(28, 44, 166, 138, WHITE, 12)
            + path("M28,72 V56 A12,12 0 0 1 40,44 H182 A12,12 0 0 1 194,56 V72 Z", BLACK)
            + circle(43, 58, 4.5, RED) + circle(57, 58, 4.5, YELLOW) + circle(71, 58, 4.5, WHITE))
    bag = (rect(42, 86, 60, 62, "#DCE4FF", 8) + path("M58,104 A14,14 0 0 1 86,104", stroke=BLACK, w=5)
           + rect(54, 102, 36, 38, RED, 8) + rect(61, 119, 22, 13, YELLOW, 3) + rect(42, 156, 40, 8, "#C3CFFA", 4))
    shirt = (rect(110, 86, 60, 62, "#DCE4FF", 8)
             + path("M126,98 L134,94 Q140,102 146,94 L154,98 L160,110 L151,114 V138 H129 V114 L120,110 Z", YELLOW)
             + rect(110, 156, 40, 8, "#C3CFFA", 4))
    report = ('<g transform="rotate(6 200 150)">' + rect(148, 96, 88, 112, BLACK, 12) + rect(154, 102, 76, 100, WHITE, 7)
              + rect(164, 114, 40, 8, BLACK, 4) + rect(164, 152, 12, 38, BLUE, 3) + rect(182, 138, 12, 52, YELLOW, 3)
              + rect(200, 146, 12, 44, RED, 3) + "</g>")
    return page + bag + shirt + report

def sheet():
    table = (rect(0, 0, 264, 236, YELLOW) + rect(84, 92, 156, 116, WHITE, 12)
             + path("M84,120 V104 A12,12 0 0 1 96,92 H228 A12,12 0 0 1 240,104 V120 Z", GREEN)
             + path("M84,150 H240 M84,179 H240 M132,120 V208 M186,120 V208", stroke="#C9D3CD", w=4)
             + rect(136, 154, 46, 21, "#BFE8D4"))
    bubble = path("M44,28 H150 A20,20 0 0 1 170,48 V84 A20,20 0 0 1 150,104 H82 L58,128 V104 H44 "
                  "A20,20 0 0 1 24,84 V48 A20,20 0 0 1 44,28 Z", BLACK)
    return table + bubble + text(97, 81, "Given", 43, 600, WHITE, -.02, "middle")

def piggy():
    pink, rose = "#FFB4C0", "#F28A9C"
    return (rect(0, 0, 264, 236, GREEN) + circle(150, 52, 27, "#D99A0B") + circle(146, 50, 27, YELLOW)
            + circle(146, 50, 17, "#FFDD85") + rect(86, 172, 30, 36, rose, 9) + rect(158, 172, 30, 36, rose, 9)
            + path("M204,128 q22,-2 18,-20 q-4,-12 -13,-4", stroke=rose, w=7)
            + f'<ellipse cx="138" cy="134" rx="78" ry="58" fill="{pink}"/>' + rect(118, 80, 52, 8, "#B94E63", 4)
            + path("M78,96 L74,64 L108,82 Z", rose, rose, 6) + f'<ellipse cx="70" cy="140" rx="21" ry="17" fill="{rose}"/>'
            + rect(61, 133, 5, 13, "#8C3A4B", 2.5) + rect(73, 133, 5, 13, "#8C3A4B", 2.5)
            + path("M94,118 q8,-9 16,0", stroke=BLACK, w=5) + circle(112, 146, 9, "#FF97A9"))

DRAWINGS = dict(shop=shop, sheet=sheet, piggy=piggy)

# ---------------------------------------------------------------- the images
def themed(theme):
    t = THEMES[theme]
    out = ""
    for i, line in enumerate(SENTENCE):
        svg, right = two_tone(0, 56 + i * 84, line, 55, -.02, t, ICONS)
        check("hero", right)
        out += svg
    save(f"hero-{theme}", W, len(SENTENCE) * 84, out, "About Umesh Perera")

    out = ""
    for i, (icon, line) in enumerate(TOOLS):
        y = 36 + i * 66
        drawing, w = ICONS[icon](t)
        out += f'<g transform="translate({(76 - w * .68) / 2:g},{y}) scale(.68)">{drawing}</g>'
        svg, right = two_tone(100, y, line, 36, -.01, t)
        check("tools", right)
        out += svg
    save(f"tools-{theme}", W, len(TOOLS) * 66 - 8, out, "Tools")

    save(f"built-{theme}", W, 76, two_tone(0, 56, PROJECTS_HEADING, 55, -.02, t)[0], plain(PROJECTS_HEADING))

    h = 236
    for name, drawing, title, linked, lines in PROJECTS:
        y = (h - (44 + len(lines) * 47)) / 2 + 36
        out = (f'<clipPath id="c"><rect width="264" height="{h}" rx="30"/></clipPath>'
               f'<g clip-path="url(#c)">{DRAWINGS[drawing]()}</g>')
        out += text(300, y, title, 43, 600, t["link"] if linked else t["ink"], -.02)
        if linked:
            out += rect(301, y + 9, width(title, 43, 600, -.02) - 2, 3.5, t["link"], 1.7)
        for i, line in enumerate(lines):
            svg, right = two_tone(300, y + 56 + i * 46, line, 35, -.01, t)
            check(name, right)
            out += svg
        save(f"{name}-{theme}", W, h, out, title)

    for i, (name, label) in enumerate(BUTTONS.items()):
        w = width(label, 24, 600) + 56
        if i == 0:
            out = rect(0, 0, w, 54, t["button"], 27) + text(28, 35, label, 24, 600, WHITE)
        else:
            out = (rect(1.5, 1.5, w - 3, 51, "none", 25.5, f'stroke="{t["ink"]}" stroke-width="3"')
                   + text(28, 35, label, 24, 600, t["ink"]))
        save(f"{name}-{theme}", round(w), 54, out, label)

def footer():
    h, horizon, night, sail = 400, 268, "#0B1238", "#F2603C"
    out = (f'<clipPath id="f"><rect width="{W}" height="{h}" rx="60"/></clipPath><g clip-path="url(#f)">'
           + rect(0, 0, W, h, "#14205A"))
    for x, y, r in ((330, 40, 2.5), (470, 215, 2.5), (560, 60, 3), (610, 165, 2.5), (800, 60, 3), (790, 190, 2.5),
                    (250, 226, 2.5), (40, 46, 2.5)):
        out += circle(x, y, r, "#C7D2FF")
    out += circle(712, 120, 52, YELLOW)
    for x, y, r in ((694, 106, 8), (728, 136, 11), (732, 98, 5)):
        out += circle(x, y, r, "#EFAA12")
    out += rect(0, horizon, W, h, "#2443C4")
    for w, y in ((120, 284), (84, 304), (104, 326), (60, 348), (80, 372)):
        out += rect(712 - w / 2, y, w, 8, YELLOW, 4)
    step = W / 9
    for y, colour, shift in ((300, "#4B6CF5", 20), (336, BLUE, 70), (374, "#4B6CF5", 40)):
        out += path(f"M{-shift},{y} " + " ".join([f"q{step / 4:.1f},-11 {step / 2:.1f},0 t{step / 2:.1f},0"] * 11),
                    stroke=colour, w=7)
    # an oruwa, the Sri Lankan outrigger boat
    out += ('<g transform="translate(452,276)">' + path("M4,-8 L10,-120 Q78,-96 84,-26 Z", sail)
            + path("M4,-8 L10,-120 L22,-115 L18,-12 Z", WHITE) + path("M6,0 L10,-124", stroke=night, w=5)
            + path("M-58,-10 H98 Q86,14 62,14 H-26 Q-48,14 -58,-10 Z", night)
            + path("M-24,12 Q-20,28 -34,30 M54,12 Q58,28 44,30", stroke=night, w=5)
            + path("M-62,31 H70", stroke=night, w=8) + "</g>")
    for i, line in enumerate(FOOTER):
        out += text(48, 106 + i * 76, line, 66, 600, WHITE, -.02)
    save("footer", W, h, out + "</g>", " ".join(FOOTER))
    for (name, label, short), (bg, fg) in zip(FOOTER_BUTTONS, ((BLUE, WHITE), (YELLOW, BLACK))):
        save(name, 420, 84, rect(0, 0, 420, 84, bg, 42) + text(210, 52, label, 27, 600, fg, -.01, "middle"), label)
        save(f"{name}-phone", 420, 124, rect(0, 0, 420, 124, bg, 62) + text(210, 79, short, 50, 600, fg, -.01, "middle"), label)

if __name__ == "__main__":
    for theme in THEMES:
        themed(theme)
    footer()
    print(f"Drew {len(list(ASSETS.glob('*.svg')))} images in {ASSETS}")
