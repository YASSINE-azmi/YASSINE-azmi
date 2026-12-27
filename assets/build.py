"""Draws dive.svg, portfolio.svg and linkedin.svg. Edit the text below, then run: python assets/build.py"""
import random
from pathlib import Path

OUT = Path(__file__).parent
W = 320  # shown at 640px wide, so one unit is one 2px "pixel", like the whale GIF
INK, WHITE, PALE, ORANGE = "#0f121a", "#f8fafc", "#d8dee2", "#f0af5f"
FLOOR = "#0a0c12"
BANDS = ["#42687f", "#395b71", "#314f64", "#294357", "#22384a", "#1c2e3e", "#172533", "#121d29", "#0e161f", FLOOR]

# 5x7 font, one hex byte per row
FONT = {k: bytes.fromhex(v) for k, v in {
    "A": "0E11111F111111", "B": "1E11111E11111E", "C": "0E11101010110E", "D": "1E11111111111E",
    "E": "1F10101E10101F", "F": "1F10101E101010", "G": "0E11101711110F", "H": "1111111F111111",
    "I": "0E04040404040E", "J": "0702020202120C", "K": "11121418141211", "L": "1010101010101F",
    "M": "111B1515111111", "N": "11191513111111", "O": "0E11111111110E", "P": "1E11111E101010",
    "Q": "0E11111115120D", "R": "1E11111E141211", "S": "0F10100E01011E", "T": "1F040404040404",
    "U": "1111111111110E", "V": "11111111110A04", "W": "11111115151B11", "X": "11110A040A1111",
    "Y": "11110A04040404", "Z": "1F01020408101F", "0": "0E11131519110E", "1": "040C040404040E",
    "2": "0E11010608101F", "-": "0000001F000000", "&": "0C12140815120D", ",": "00000000040408",
    ".": "00000000000404", ">": "10080402040810", " ": "00000000000000"}.items()}

CSS = """
.bob{animation:bob 3s steps(4) infinite alternate}
.swim{animation:swim 24s linear infinite}
.rise{animation:rise 9s linear infinite}
.sway{animation:sway 2s steps(2) infinite alternate}
.pulse{animation:pulse 2.4s ease-in-out infinite alternate}
@keyframes bob{to{transform:translateY(-4px)}}
@keyframes swim{from{transform:translateX(var(--a))}to{transform:translateX(var(--b))}}
@keyframes rise{from{transform:translateY(0);opacity:.8}to{transform:translateY(-90px);opacity:0}}
@keyframes sway{to{transform:translateX(2px)}}
@keyframes pulse{from{opacity:.25}to{opacity:.9}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def width(s, k):
    return (len(s) * 6 - 1) * k


def text(s, x, y, k=1, fill=WHITE, outline=INK):
    d = ""
    for i, ch in enumerate(s):
        for r, bits in enumerate(FONT[ch]):
            for c in range(5):
                if bits >> (4 - c) & 1:
                    d += f"M{x + (i * 6 + c) * k} {y + r * k}h{k}v{k}h-{k}z"
    edge = f'<path d="{d}" fill="none" stroke="{outline}" stroke-width="{min(k, 2)}"/>' if outline else ""
    return f'{edge}<path d="{d}" fill="{fill}"/>'


def center(s, y, k=1, **kw):
    return text(s, (W - width(s, k)) // 2, y, k, **kw)


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'


def sprite(rows, colors, x, y, k=2):
    return "".join(rect(x + c * k, y + r * k, k, k, colors[ch]) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch in colors)


def anim(cls, body, delay=0, style=""):
    return f'<g class="{cls}" style="animation-delay:-{delay}s;{style}">{body}</g>'


FISH = ["#...###..", "##.#####.", ".######o#", "##.#####.", "#...###.."]
JELLY = ["..#####..", ".#######.", "#########", "#########", ".#.#.#.#.", ".#.#.#.#.", "#..#.#..#", "...#.#..."]
ANGLER = [".........###..", "........#..oo.", "#....####..oo.", "##..######....", "#########e##..",
          "########w#w#w.", "########......", "##..####w#w##.", "#....#######.."]


def fish(x, y, color, delay):
    return anim("swim", sprite(FISH, {"#": color, "o": INK}, x, y), delay, f"--a:{-x - 20}px;--b:{W + 4 - x}px")


def bubble(x, y, delay):
    return anim("rise", f'<path d="M{x+1} {y}h2v1h1v2h-1v1h-2v-1h-1v-2h1z" fill="none" stroke="{PALE}" stroke-width=".8"/>', delay)


def depth(label, y):
    line = "".join(rect(x, y + 3, 4, 1, PALE, 'opacity=".35"') for x in range(20 + width(label, 1), W - 12, 8))
    return text(label, 12, y, fill=PALE) + line


def skill(name, color, x, y, delay, glow=False):
    body = ""
    if glow:
        body = f'<ellipse class="pulse" cx="{x + 7 + width(name, 3) // 2}" cy="{y + 10}" rx="{width(name, 3) // 2 + 26}" ry="26" fill="url(#glow)"/>'
    k = 3 if glow else 2
    body += rect(x - 1, y + k - 1, 5 * k + 2, 5 * k + 2, INK) + rect(x, y + k, 5 * k, 5 * k, color)
    return anim("bob", body + text(name, x + 7 * k, y, k), delay)


def svg(name, h, title, body):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="640" height="{h * 2}" role="img" shape-rendering="crispEdges">'
        f'<title>{title}</title><style>{CSS}</style>{body}</svg>\n', encoding="utf-8", newline="\n")


def dive():
    h, step = 424, 43
    b = '<defs><radialGradient id="glow"><stop stop-color="#f0af5f" stop-opacity=".5"/><stop offset="1" stop-color="#f0af5f" stop-opacity="0"/></radialGradient>'
    for i, c in enumerate(BANDS):
        b += f'<pattern id="d{i}" width="4" height="4" patternUnits="userSpaceOnUse">{rect(0, 0, 2, 2, c)}{rect(2, 2, 2, 2, c)}</pattern>'
    b += "</defs>"
    for i, c in enumerate(BANDS):
        top = 8 + i * step
        b += rect(0, top, W, h - top, c)
        if i:
            b += rect(0, top - top % 4 - 8, W, 8 + top % 4, f"url(#d{i})")
    # stepped wave crest, transparent above so it sits on either GitHub theme
    for x in range(0, W, 16):
        b += rect(x, 5, 8, 3, BANDS[0]) + rect(x + 2, 3, 4, 2, PALE) + rect(x + 8, 7, 8, 1, PALE)
    for x, w in ((40, 26), (130, 16), (226, 34)):
        b += f'<path class="pulse" d="M{x} 8h{w}l-30 170h-{w}z" fill="{PALE}" fill-opacity=".09"/>'

    b += center("YASSINE AZMI", 24, 3)
    b += center("SOFTWARE ENGINEERING STUDENT", 54) + center("AGADIR, MOROCCO", 66, fill=PALE)
    tag = "OPEN TO INTERNSHIPS"
    x = (W - width(tag, 1)) // 2
    b += rect(x - 14, 79, width(tag, 1) + 22, 15, INK) + rect(x - 9, 84, 5, 5, ORANGE, 'class="pulse"') + text(tag, x, 83, fill=ORANGE)

    b += depth("-20M  WEB", 112)
    b += fish(272, 124, ORANGE, 3) + fish(12, 158, PALE, 14) + fish(34, 170, PALE, 14)
    b += skill("PHP", "#7a86b8", 44, 134, 0) + skill("JAVASCRIPT", "#f1e05a", 138, 142, 1) + skill("TYPESCRIPT", "#3178c6", 84, 174, 2)

    b += depth("-200M  APPS & DATA", 212)
    b += skill("PYTHON", "#4b8bbe", 46, 238, 1.5) + skill("JAVA", "#b07219", 192, 246, .5) + skill("SQL", "#e38c00", 118, 276, 2.5)
    b += anim("bob", sprite(JELLY, {"#": "#827a9a"}, 268, 268), 1) + anim("bob", sprite(JELLY, {"#": "#827a9a"}, 40, 272), 2)
    for i, x in enumerate((24, 100, 178, 246, 298)):
        b += bubble(x, 300 + i % 2 * 12, i * 1.9)

    b += depth("-1000M  SYSTEMS", 314)
    b += skill("RUST", "#dea584", 62, 350, 0, True) + skill("C", "#9c948f", 212, 366, 1.5, True)
    b += anim("bob", sprite(ANGLER, {"#": "#504947", "e": WHITE, "w": PALE, "o": ORANGE}, 272, 334, 3), 2)
    rnd = random.Random(4)
    for i in range(16):
        b += rect(rnd.randrange(8, W - 8), rnd.randrange(330, h - 4), 1, 1, PALE, f'class="pulse" style="animation-delay:-{i * .3:.1f}s"')
    svg("dive.svg", h, "Yassine Azmi, software engineering student in Agadir, Morocco. Open to internships. "
        "Skills: PHP, JavaScript, TypeScript, Python, Java, SQL, Rust, C.", b)


def kelp(x, base, n, delay):
    return anim("sway", "".join(rect(x + i % 2 * 2, base - i * 4 - 4, 2, 4, "#3b4a3a") + (rect(x + 4 - i % 2 * 6, base - i * 4 - 3, 2, 2, "#56664c") if i % 2 else "") for i in range(n)), delay)


def portfolio():
    h, rnd = 84, random.Random(7)
    b = '<defs><radialGradient id="glow"><stop stop-color="#f0af5f" stop-opacity=".45"/><stop offset="1" stop-color="#f0af5f" stop-opacity="0"/></radialGradient></defs>'
    b += rect(0, 0, W, h, FLOOR) + f'<ellipse class="pulse" cx="160" cy="38" rx="158" ry="38" fill="url(#glow)"/>'
    for x, n, d in ((12, 9, 0), (22, 6, 1), (290, 7, .5), (302, 10, 1.5)):
        b += kelp(x, 72, n, d)
    for x in range(0, W, 8):
        y = 68 + rnd.randrange(4)
        b += rect(x, y, 8, h - y, "#332f2f") + rect(x, y, 8, 1, "#504947")
    label = "DIVE INTO MY PORTFOLIO"
    b += rect(18, 14, 284, 44, INK) + rect(20, 12, 280, 48, INK) + rect(20, 14, 280, 44, ORANGE) + rect(20, 54, 280, 4, "#b57a35")
    b += rect(20, 14, 280, 2, "#ffd699")
    b += center(label, 21, 2, fill=INK, outline=None) + center("YASSINE.WORK  >", 42, fill=INK, outline=None)
    svg("portfolio.svg", h, "Dive into my portfolio: yassine.work", b)


def linkedin():
    h, rnd = 44, random.Random(9)
    b = rect(0, 0, W, h, "#332f2f")
    for _ in range(60):
        b += rect(rnd.randrange(0, W, 2), rnd.randrange(0, h, 2), 2, 2, rnd.choice(["#504947", "#1e1b1c", "#625f5f"]))
    b += rect(95, 9, 130, 26, INK) + rect(97, 7, 126, 30, INK) + rect(97, 9, 126, 26, PALE) + rect(97, 32, 126, 3, "#9c948f")
    b += center("LINKEDIN", 14, 2, fill=INK, outline=None)
    svg("linkedin.svg", h, "Yassine Azmi on LinkedIn", b)


dive()
portfolio()
linkedin()
