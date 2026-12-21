"""Draws the pixel art of this README in the style of duev.space.

Sprites, font and palette are copied from the site (static/js/site.js, static/css/site.css).
Run: python3 img/make.py
"""

import random
from pathlib import Path

HERE = Path(__file__).parent
RAMP = ["#0d0a1c", "#360741", "#42527a", "#3b8a86", "#75c078", "#d6c951"]
BG, LINE, INK, DIM, A1, A2, A3 = "#0d0b17", "#2c2a48", "#e8e6de", "#a29fb5", "#d6c951", "#75c078", "#360741"

SPRITES = {
    "term": "............555555555555534355555555511111111115514111111115511411111115514144411115511111111115511111111115555555555555....5555......55555555..",
    "chip": "..4.4..4.4....4.4..4.4..445555555544..51111115..445133331544..51344315....51344315..445133331544..51111115..445555555544..4.4..4.4....4.4..4.4..",
    "pulse": "555555555555511111111115511111111115511111141115511111414115544111414115511414111445511141111115511111111115555555555555.....55........555555...",
    "comet": "........444........45554......345554.....3345544....3.33444....3.3.3......3.2.3......2.3.2......2.2.2........2.2........2.2..........2..........",
    "rock": ".................3333......33444433...3445444443..3444444343.33443344443.34443344433..344444443...3344434433...3344433.......333................",
    "flame": ".....4...........44.........444.........4434..4....443344.4....4333444....44355344....43555534....43555534.....435534.....22222222...2.2.2.2.2..",
    "penguin": "....2222.......222222.....22522522....22244222....22555522...2225555222..2255555522..2255555522...25555552....22555522.....222222.....444..444..",
    "scope": "..........55........5545......554455....55445555..5544555....3355555.....333.4...........4..........4.4........4...4......4.....4...............",
    "nebo": ".........3...............5............3.......4....5............35............3533.........3..35.......3...3.......53.3..........35...3.........",
    "tibro": ".................................3..........555.....2222232...222.....22.22..44...2222...44..22.22.....222...2222222............................",
    "doppio": "...3...3........3...3......3...3.................555555555...544444445...5444444455..544444445.5.5444444455...5444445...555555555555.2222222222.",
}

_F = (
    "AehhvhhhBuhhuhhuCehgggheDuhhhhhuEvgguggvFvggugggGehgnhhfHhhhvhhhIs88888sJ72222icKhikokihLggggggv"
    "MhrllhhhNhhpljhhOehhhhhePuhhugggQehhhlidRuhhukihSfgge11uTv444444UhhhhhheVhhhhha4WhhhlllaXhha4ahh"
    "Yhha4444Zv1248gv0ehjlphe18o8888s2eh1248v3v2421he426aiv225vgu11he668guhhe7v1248888ehhehhe9ehhf12c"
    ".00000oo,000088g&cik8lid·000oo00+044v440-000u000"
)
FONT = {" ": ([0] * 7, 3)}
for i in range(0, len(_F), 8):
    rows = [int(c, 32) for c in _F[i + 1 : i + 8]]
    mask = 0
    for r in rows:
        mask |= r
    FONT[_F[i]] = (rows, max(c + 1 for c in range(5) if mask & (16 >> c)))


def text_pixels(text):
    """Pixels of a line of text: a set of (x, y), and its width."""
    px, x = set(), 0
    for ch in text.upper():
        rows, w = FONT.get(ch, FONT[" "])
        for y, row in enumerate(rows):
            for c in range(5):
                if row & (16 >> c):
                    px.add((x + c, y))
        x += w + 1
    return px, x - 1


def rects(pixels, color, s, ox=0, oy=0):
    """Pixels as SVG rects, horizontal runs merged."""
    out, todo = [], set(pixels)
    for x, y in sorted(pixels, key=lambda p: (p[1], p[0])):
        if (x, y) not in todo:
            continue
        n = 0
        while (x + n, y) in todo:
            todo.discard((x + n, y))
            n += 1
        out.append(f'<rect x="{ox + x * s}" y="{oy + y * s}" width="{n * s}" height="{s}" fill="{color}"/>')
    return "".join(out)


def svg(w, h, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'shape-rendering="crispEdges">{body}</svg>\n'
    )


def sprite(name, s=4, pad=6):
    side = 12 * s + 2 * pad
    body = f'<rect width="{side}" height="{side}" fill="{BG}"/>'
    body += f'<rect x="1" y="1" width="{side - 2}" height="{side - 2}" fill="none" stroke="{LINE}" stroke-width="2"/>'
    for d in "12345":
        px = {(i % 12, i // 12) for i, c in enumerate(SPRITES[name]) if c == d}
        body += rects(px, RAMP[int(d)], s, pad, pad)
    return svg(side, side, body)


def tab(label, s=3):
    px, w = text_pixels(label)
    width, height = (w + 9) * s, 13 * s
    body = f'<rect width="{width}" height="{height}" fill="{A1}"/>'
    body += rects({(x + 1, y + 1) for x, y in px}, A2, s, 4 * s, 3 * s)
    body += rects(px, BG, s, 4 * s, 3 * s)
    return svg(width, height, body)


def banner(w=840, h=168):
    rng = random.Random(7)
    body = f'<rect width="{w}" height="{h}" fill="{BG}"/>'
    for _ in range(150):
        x, y = rng.randrange(0, w, 4), rng.randrange(0, h, 4)
        body += f'<rect x="{x}" y="{y}" width="4" height="4" fill="{rng.choice(RAMP[2:])}"/>'
    px, tw = text_pixels("Dmitry Duev")
    s = 6
    body += f'<rect x="20" y="32" width="{(tw + 4) * s}" height="{11 * s}" fill="{BG}"/>'
    body += rects({(x + 1, y + 1) for x, y in px}, A3, s, 32, 44)
    body += rects(px, INK, s, 32, 44)
    px, tw = text_pixels("staff engineer · ai infra · recovering astronomer")
    body += f'<rect x="24" y="108" width="{(tw + 4) * 2}" height="26" fill="{BG}"/>'
    body += rects(px, A1, 2, 32, 114)
    for d in "2345":  # a comet, tail trailing off the top right
        px = {(i % 12, i // 12) for i, c in enumerate(SPRITES["comet"]) if c == d}
        body += rects({(11 - x, y) for x, y in px}, RAMP[int(d)], 10, w - 150, 24)
    return svg(w, h, body)


if __name__ == "__main__":
    (HERE / "banner.svg").write_text(banner())
    for name in SPRITES:
        (HERE / f"{name}.svg").write_text(sprite(name))
    for label in ("AI infra", "Spacecraft", "Sky surveys", "Links"):
        (HERE / f"tab-{label.lower().replace(' ', '-')}.svg").write_text(tab(label))
