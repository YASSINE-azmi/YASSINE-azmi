"""Draws dive.svg, portfolio.svg and linkedin.svg. Edit the text below, then run: python assets/build.py"""
import math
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
.ripple{animation:ripple 1.6s ease-in-out infinite alternate}
.drift{animation:drift 7s ease-in-out infinite alternate}
.swim{animation:swim 24s linear infinite}
.rise{animation:rise 9s linear infinite}
.snow{animation:snow 14s linear infinite}
.sway{animation:sway 2s steps(2) infinite alternate}
.rays{animation:rays 9s ease-in-out infinite alternate}
.wave{animation:wave 4s linear infinite}
.pulse{animation:pulse 2.4s ease-in-out infinite alternate}
.shine{animation:shine 6s ease-in infinite}
.nudge{animation:nudge .6s steps(3) infinite alternate}
.blink{animation:blink 5s step-end infinite}
.look{animation:look 6s step-end infinite}
.f1{animation:f1 .5s step-end infinite}
.f2{opacity:0;animation:f2 .5s step-end infinite}
@keyframes bob{to{transform:translateY(-4px)}}
@keyframes ripple{from{transform:translateY(-1.5px)}to{transform:translateY(1.5px)}}
@keyframes drift{from{transform:translateX(-5px)}to{transform:translateX(5px)}}
@keyframes swim{from{transform:translateX(var(--a))}to{transform:translateX(var(--b))}}
@keyframes rise{0%{transform:translate(0,0);opacity:0}10%{opacity:.8}30%{transform:translate(3px,-27px)}60%{transform:translate(-3px,-54px)}100%{transform:translate(2px,-90px);opacity:0}}
@keyframes snow{0%{transform:translate(0,-20px);opacity:0}20%,80%{opacity:.7}100%{transform:translate(8px,30px);opacity:0}}
@keyframes sway{to{transform:translateX(2px)}}
@keyframes rays{from{transform:skewX(-5deg)}to{transform:skewX(7deg)}}
@keyframes wave{to{transform:translateX(-16px)}}
@keyframes pulse{from{opacity:.25}to{opacity:.9}}
@keyframes shine{0%,55%{transform:translateX(0)}100%{transform:translateX(var(--b))}}
@keyframes nudge{to{transform:translateX(3px)}}
@keyframes blink{0%,100%{opacity:0}92%{opacity:1}96%{opacity:0}}
@keyframes look{0%,100%{transform:none}35%{transform:translateX(2px)}70%{transform:translateX(1px)}}
@keyframes f1{50%{opacity:0}}
@keyframes f2{50%{opacity:1}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.move{display:none}}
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


FISH = ["#...###..", "##.#####.", ".######o#", "##.#####.", "#...###.."]  # schoolmates need different delays
JELLY = ["..#####..", ".#######.", "#########", "#########", ".#.#.#.#.", ".#.#.#.#.", "#..#.#..#", "...#.#..."]
ANGLER = [".........###..", "........#..oo.", "#....####..oo.", "##..######....", "#########e##..",
          "########w#w#w.", "########......", "##..####w#w##.", "#....#######.."]


FISH2 = ["....###..", ".#.#####.", ".######o#", ".#.#####.", "....###.."]
JELLY2 = [".........", "..#####..", "#########", "#########", "#.#.#.#.#", ".#.#.#.#.", ".#..#..#.", "..#...#.."]
CRAB = ["#.......#", "##.o.o.##", ".#.#.#.#.", "..#####..", ".#######.", "#.#...#.#"]
CRAB2 = ["##.....##", "#..o.o..#", ".#.#.#.#.", "..#####..", ".#######.", ".#.#.#.#."]


def frames(a, b, colors, x, y, k=2):
    return f'<g class="f1">{sprite(a, colors, x, y, k)}</g><g class="f2">{sprite(b, colors, x, y, k)}</g>'


def fish(x, y, color, delay, secs=24, left=False, k=2):
    a, b = ([row.ljust(9, ".")[::-1] for row in f] if left else f for f in (FISH, FISH2))
    ends = (-x - 9 * k - 2, W + 2 - x)
    start, end = reversed(ends) if left else ends
    body = f'<g class="ripple">{frames(a, b, {"#": color, "o": INK}, x, y, k)}</g>'
    return anim("swim", body, delay, f"animation-duration:{secs}s;--a:{start}px;--b:{end}px")


def giant(y, delay):
    """A far-off whale: vertical slices ripple one after another, so it undulates."""
    b = ""
    for i in range(24):
        t = i / 23
        th = max(4, round(34 * (t ** .9) * (1 - t ** 5)) // 2 * 2 + 4)
        part = rect(i * 5, y - th // 2, 5, th, "#6f8ba0")
        if i < 3:
            part += rect(i * 5, y - 12 + i * 4, 5, 5, "#6f8ba0") + rect(i * 5, y + 8 - i * 4, 5, 5, "#6f8ba0")
        if 11 <= i <= 16:
            part += rect(i * 5, y + th // 2 - 2, 5, (i - 10) * 4, "#6f8ba0")
        b += anim("ripple", part, 9 - i * .09)
    return f'<g class="move" opacity=".22">{anim("swim", b, delay, f"animation-duration:46s;--a:-130px;--b:{W + 10}px")}</g>'


def snow(x, y, delay):
    return anim("snow", rect(x, y, 1, 1, PALE), delay)


def bubble(x, y, delay):
    return anim("rise", f'<path d="M{x+1} {y}h2v1h1v2h-1v1h-2v-1h-1v-2h1z" fill="none" stroke="{PALE}" stroke-width=".8"/>', delay)


def depth(label, y):
    line = "".join(rect(x, y + 3, 4, 1, PALE, 'opacity=".35"') for x in range(20 + width(label, 1), W - 12, 8))
    return text(label, 12, y, fill=PALE) + anim("drift", line)


def stamp(px, rows, x, y, color):
    px.update({(x + c, y + r): color for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"})


def glyph(ch):
    return ["".join("#" if bits >> (4 - c) & 1 else "." for c in range(5)) for bits in FONT[ch]]


def tile(letters, bg, fg):
    px = {(x, y): bg for x in range(18) for y in range(18)}
    for i, ch in enumerate(letters):
        stamp(px, glyph(ch), 6 + i * 6, 9, fg)
    return px


def art(rows, colors):
    return {(c, r): colors[ch] for r, row in enumerate(rows) for c, ch in enumerate(row) if ch in colors}


def php():
    px = {(x, y): "#777bb3" for x in range(22) for y in range(13) if ((x - 10.5) / 11) ** 2 + ((y - 6) / 6.6) ** 2 <= 1}
    stamp(px, ["....#......", "##..##..##.", "#.#.#.#.#.#", "##..#.#.##.", "#.......#.."], 6, 4, WHITE)
    return px


def python_logo():
    top = [".....bbbbbb.....", "....b.bbbbbb....", "....bbbbbbbb....", "........bbbb....",
           ".bbbbbbbbbbb.yy.", "bbbbbbbbbbbb.yyy", "bbbbbbbbbbbb.yyy", "bbbbbbbbbbb.yyyy"]
    return art(top + [row[::-1].translate(str.maketrans("by", "yb")) for row in top[::-1]], {"b": "#3f7cac", "y": "#ffd343"})


def java():
    return art(["........o.......", ".......oo.......", "......oo..o.....", ".....oo.oo......", ".....oo.o.......",
                "......o.oo......", ".......o.o......", "................", "..bbbbbbbbbb....", "..bbbbbbbbbbbb..",
                "..bbbbbbbbbb..b.", "...bbbbbbbb...b.", "...bbbbbbbbbbb..", "....bbbbbb......", ".b............b.",
                "..bbbbbbbbbbbb.."], {"o": "#f89820", "b": "#6a9fc0"})


def sql():  # SQL has no logo, so the usual database cylinder
    disk = ["##############", "d############d", "#dd########dd#", "###dddddddd###"]
    return art(["...llllllll...", ".llllllllllll.", "llllllllllllll", "#llllllllllll#", "###llllllll###"] + disk + disk
               + ["##############", ".############.", "...########..."], {"l": "#ffc261", "#": "#e38c00", "d": "#8a5200"})


# Rust logo by the Rust Foundation, CC-BY 4.0 (https://creativecommons.org/licenses/by/4.0/), traced to 54x54 and recoloured.
# One hex number per row.
RUST = (
    "0000000c000000 0000018c600000 000031dee30000 00003bfff70000 00023fffff1000 0003fff3fff000 "
    "0003ffe3fff000 0003fff3fff000 003ffc3f0fff00 003ff01c03ff00 003fc00000ff00 003f8000007f00 "
    "03fe0000001ff0 01fe0000000fe0 01fffffffe0fe0 01ffffffff07e0 0fffffffff83fc 0fffffffffc3fc "
    "07ffffffffc3f8 03bfffffffe770 0718ff807fe638 1f1cff803fce3e 1ff8ff807fcffe 0ff0ffffff83fc "
    "07c0ffffff00f8 0f80fffffe007c 3f80fffffe007f 3f80ffffff007f 0f80ffffff81fc 0780ff81ff83f8 "
    "0fc0ff80ffc3fc 1fc0ff807fc3fe 1ffffff87ffffe 07fffffc7ffff8 03fffffc7ffff0 07fffffc3ffff8 "
    "0ffffffc3ffffc 0ffffffc1ffffc 01fffff80fffe0 01fc0000000fe0 01fff00003dfe0 03fff00003fff0 "
    "003f3000033f00 003e1000063f00 003f3800073f00 003ffe001fff00 0003ffe1fff000 0003fffffff000 "
    "0003fffffff000 00023fffff1000 00003bfff70000 000031dee30000 0000018c600000 0000000c000000").split()


def rust():
    return {(x, y): "#dea584" for y, row in enumerate(RUST) for x in range(54) if int(row, 16) >> (53 - x) & 1}


def c_logo():
    px = {}
    for x in range(17):
        for y in range(19):
            dx, dy = abs(x - 8), abs(y - 9)
            if dx <= 8 and dy <= 9 - dx * .5:
                d = math.hypot(x - 8, y - 9)
                px[x, y] = WHITE if 3 <= d <= 5.2 and not (x > 8 and dy < x - 8) else "#5c9bd6" if x + y < 17 else "#2f6ca8"
    return px


def mix(a, b, t):
    return "#" + "".join(f"{round(int(a[i:i+2], 16) * (1 - t) + int(b[i:i+2], 16) * t):02x}" for i in (1, 3, 5))


# zone: light from above, water colour below, how strong, what grows on it, chance of growth
ZONES = {"sun": ("#fff6d8", "#294357", .30, "#6f9f5b", .30), "twilight": ("#a9c4d6", "#172533", .42, "#b9c2bd", .16),
         "abyss": ("#ffffff", FLOOR, .22, "", 0)}


def logo(px, x, y, k, zone):
    """Light a logo for its depth: bright on top, sinking into the water colour, overgrown or glowing."""
    light, water, power, growth, chance = ZONES[zone]
    rnd, h = random.Random(len(px)), max(r for _, r in px)
    lit = {}
    for (c, r), color in px.items():
        t = r / h
        lit[c, r] = mix(color, light, power * (1 - 2 * t)) if t < .5 else mix(color, water, power * (2 * t - 1))
    for c, r in sorted(px):
        if (c, r - 1) not in px and rnd.random() < chance:
            for d in range(rnd.choice((1, 1, 2)) if zone == "sun" else 1):
                if (c, r + d) in px:
                    lit[c, r + d] = mix(growth, water, .15 * d)
    paths = {}
    for (c, r), color in lit.items():
        if lit.get((c - 1, r)) != color:  # draw each run of equal pixels once
            n = next(n for n in range(1, 99) if lit.get((c + n, r)) != color) * k
            paths[color] = paths.get(color, "") + f"M{x + c * k} {y + r * k}h{n}v{k}h-{n}z"
    edge = f'<path d="{"".join(paths.values())}" fill="none" stroke="{INK}" stroke-width="2"/>'
    return edge + "".join(f'<path d="{d}" fill="{color}"/>' for color, d in paths.items())


def skill(name, px, x, y, delay, zone, glow="", size=0):
    k = 3 if zone == "abyss" else 2
    size = size or k
    w, h = ((max(p[i] for p in px) + 1) * size for i in (0, 1))
    body = logo(px, x, y, size, zone)
    if glow:
        body = f'<circle class="pulse" cx="{x + w // 2}" cy="{y + h // 2}" r="{w * 3 // 4}" fill="url(#{glow})"/>' + body
    return anim("drift", anim("bob", body + text(name, x + w + 7, y + (h - 7 * k) // 2, k), delay), delay * 3)


def svg(name, h, title, body):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="640" height="{h * 2}" role="img" shape-rendering="crispEdges">'
        f'<title>{title}</title><style>{CSS}</style>{body}</svg>\n', encoding="utf-8", newline="\n")


def dive():
    h, step = 424, 43
    b = '<defs><radialGradient id="glow"><stop stop-color="#f0af5f" stop-opacity=".5"/><stop offset="1" stop-color="#f0af5f" stop-opacity="0"/></radialGradient>'
    b += '<radialGradient id="blue"><stop stop-color="#5c9bd6" stop-opacity=".6"/><stop offset="1" stop-color="#5c9bd6" stop-opacity="0"/></radialGradient>'
    for i, c in enumerate(BANDS):
        b += f'<pattern id="d{i}" width="4" height="4" patternUnits="userSpaceOnUse">{rect(0, 0, 2, 2, c)}{rect(2, 2, 2, 2, c)}</pattern>'
    b += "</defs>"
    for i, c in enumerate(BANDS):
        top = 8 + i * step
        b += rect(0, top, W, h - top, c)
        if i:
            b += rect(0, top - top % 4 - 8, W, 8 + top % 4, f"url(#d{i})")
    # stepped wave crest, transparent above so it sits on either GitHub theme
    back = "".join(rect(x + 8, 3, 8, 5, "#5d8399") for x in range(-16, W + 32, 16))
    crest = "".join(rect(x, 5, 8, 3, BANDS[0]) + rect(x + 2, 3, 4, 2, PALE) + rect(x + 8, 7, 8, 1, PALE) for x in range(-16, W + 32, 16))
    b += anim("wave", back, 0, "animation-duration:7s;animation-direction:reverse") + anim("wave", crest)
    for i, (x, w) in enumerate(((40, 26), (130, 16), (226, 34))):
        b += anim("rays", f'<path class="pulse" style="animation-delay:-{i * 1.3}s" d="M{x} 8h{w}l-30 170h-{w}z" fill="{PALE}" fill-opacity=".12"/>', i * 4)
    b += giant(292, 17)

    b += center("YASSINE AZMI", 24, 3)
    b += center("SOFTWARE ENGINEERING STUDENT", 54) + center("AGADIR, MOROCCO", 66, fill=PALE)
    tag = "OPEN TO INTERNSHIPS"
    x = (W - width(tag, 1)) // 2
    b += rect(x - 14, 79, width(tag, 1) + 22, 15, INK) + rect(x - 9, 84, 5, 5, ORANGE, 'class="pulse"') + text(tag, x, 83, fill=ORANGE)

    b += depth("-20M  WEB", 112)
    b += fish(272, 124, ORANGE, 3, 19) + fish(12, 158, PALE, 14) + fish(34, 170, PALE, 15.6)
    b += fish(230, 196, "#7fa3b5", 8, 30, True) + fish(252, 188, "#7fa3b5", 10.2, 30, True) + fish(150, 102, "#9cc0cf", 5, 34, True, 1) + fish(162, 106, "#9cc0cf", 6.4, 34, True, 1)
    b += skill("PHP", php(), 24, 130, 0, "sun") + skill("JAVASCRIPT", tile("JS", "#f1e05a", INK), 138, 127, 1, "sun")
    b += skill("TYPESCRIPT", tile("TS", "#3178c6", WHITE), 72, 169, 2, "sun")

    b += depth("-200M  APPS & DATA", 212)
    b += skill("PYTHON", python_logo(), 26, 230, 1.5, "twilight") + skill("JAVA", java(), 196, 230, .5, "twilight") + skill("SQL", sql(), 114, 272, 2.5, "twilight")
    b += "".join(anim("drift", anim("bob", frames(JELLY, JELLY2, {"#": c}, x, y), d), d * 2) for c, x, y, d in (("#827a9a", 268, 268, 1), ("#827a9a", 40, 272, 2), ("#61546e", 222, 284, 3)))
    for i, x in enumerate((24, 100, 178, 246, 298, 62, 140, 210, 284, 120)):
        b += bubble(x, (300, 200, 410)[i % 3] + i % 2 * 8, i * 1.7)

    b += depth("-1000M  SYSTEMS", 314)
    b += skill("RUST", rust(), 24, 334, 0, "abyss", "glow", 1) + skill("C", c_logo(), 184, 350, 1.5, "abyss", "blue")
    b += anim("drift", anim("bob", sprite(ANGLER, {"#": "#504947", "e": WHITE, "w": PALE, "o": ORANGE}, 268, 334, 3) + '<circle class="pulse" cx="304" cy="338" r="16" fill="url(#glow)"/>', 2), 2)
    rnd = random.Random(4)
    for i in range(26):
        b += snow(rnd.randrange(8, W - 16), rnd.randrange(230, h - 34), round(i * .9, 1))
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
    for i, x in enumerate((10, 60, 262, 308)):
        b += bubble(x, 66, i * 2.3)
    label = "DIVE INTO MY PORTFOLIO"
    b += rect(18, 14, 284, 44, INK) + rect(20, 12, 280, 48, INK) + rect(20, 14, 280, 44, ORANGE) + rect(20, 54, 280, 4, "#b57a35")
    b += rect(20, 14, 280, 2, "#ffd699")
    b += center(label, 21, 2, fill=INK, outline=None) + center("YASSINE.WORK  ", 42, fill=INK, outline=None) + anim("nudge", text(">", 200, 42, fill=INK, outline=None))
    b += f'<clipPath id="c">{rect(20, 14, 280, 44, INK)}</clipPath><g clip-path="url(#c)">'
    b += anim("shine", f'<path d="M-30 58l20-44h18l-20 44z" fill="{WHITE}" fill-opacity=".3"/>', 0, "--b:360px") + "</g>"
    b += anim("swim", frames(CRAB, CRAB2, {"#": "#c8643c", "o": WHITE}, 40, 64), 6, "animation-duration:16s;animation-timing-function:steps(80);animation-direction:alternate;--a:0px;--b:220px")
    svg("portfolio.svg", h, "Dive into my portfolio: yassine.work", b)


def linkedin():
    h, rnd = 44, random.Random(9)
    b = rect(0, 0, W, h, "#332f2f")
    for _ in range(60):
        b += rect(rnd.randrange(0, W, 2), rnd.randrange(0, h, 2), 2, 2, rnd.choice(["#504947", "#1e1b1c", "#625f5f"]))
    b += rect(95, 9, 130, 26, INK) + rect(97, 7, 126, 30, INK) + rect(97, 9, 126, 26, PALE) + rect(97, 32, 126, 3, "#9c948f")
    b += center("LINKEDIN", 14, 2, fill=INK, outline=None)
    b += f'<clipPath id="c">{rect(97, 9, 126, 26, INK)}</clipPath><g clip-path="url(#c)">'
    b += anim("shine", f'<path d="M70 36l12-28h10l-12 28z" fill="{WHITE}" fill-opacity=".9"/>', 3, "--b:170px") + "</g>"
    for x, d in ((40, 0), (264, 2.4)):  # something hiding in the sand
        b += rect(x - 3, 17, 22, 10, "#1e1b1c")
        b += "".join(rect(x + e, 19, 6, 6, WHITE) + anim("look", rect(x + e + 1, 21, 3, 3, INK), d) for e in (0, 10))
        b += anim("blink", rect(x - 1, 18, 18, 8, "#1e1b1c"), d, "opacity:0")
    svg("linkedin.svg", h, "Yassine Azmi on LinkedIn", b)


dive()
portfolio()
linkedin()
