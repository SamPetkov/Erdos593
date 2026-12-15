"""Rebuild motion.gif beside this file with Python 3 and Pillow.

    python -m pip install Pillow
    python make_motion.py
"""

from itertools import product
from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


WIDTH, HEIGHT, SCALE = 840, 430, 3
INK = (11, 25, 43)
PAPER = (248, 243, 229)
MUTED = (167, 193, 214)
LINE = (45, 70, 96)
EDGE = (97, 137, 168)
FILL = (25, 51, 76)
MINT = (69, 224, 196)
HONEY = (255, 195, 91)
CORAL = (255, 123, 108)


def font(size, bold=False):
    family = "segoeuib" if bold else "segoeui"
    fallback = "DejaVuSans-Bold" if bold else "DejaVuSans"
    for name in (f"C:/Windows/Fonts/{family}.ttf", f"{fallback}.ttf"):
        try:
            return ImageFont.truetype(name, size * SCALE)
        except OSError:
            continue
    return ImageFont.load_default(size=size * SCALE)


HEADER = font(25, True)
KEY = font(17)
NUMBER = font(40, True)
UNITS = font(18)
RESULT = font(22, True)


def mix(a, b, amount):
    return tuple(round(x + amount * (y - x)) for x, y in zip(a, b))


def ease(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


def xy(point):
    return tuple(round(x * SCALE) for x in point)


def dot(draw, point, radius, color):
    x, y = point
    draw.ellipse([xy((x - radius, y - radius)), xy((x + radius, y + radius))], color)


def diamond(draw, point, radius, color):
    x, y = point
    draw.polygon([xy(p) for p in ((x - radius, y), (x, y - radius),
                                  (x + radius, y), (x, y + radius))], color)


def segment(draw, a, b, width, color):
    draw.line([xy(a), xy(b)], color, round(width * SCALE))


def label(draw, point, string, face, color=PAPER, anchor="mm"):
    draw.text(xy(point), string, color, face, anchor=anchor)


def hull(draw, points, radius, color):
    """Round off a shaded triple at each of its three vertices."""
    draw.polygon([xy(p) for p in points], color)
    for a, b in zip(points, points[1:] + points[:1]):
        segment(draw, a, b, 2 * radius, color)
        dot(draw, a, radius, color)


def cycle(n):
    # Each edge receives a unique private vertex in the range [n, 2n).
    return [(i, (i + 1) % n, n + i) for i in range(n)]


def check_cycle(n):
    triples = cycle(n)
    assert all(sum(x in edge for edge in triples) == (2 if x < n else 1)
               for x in range(2 * n))
    # The alternating assignment concerns the underlying graph, not all
    # vertices of the triple system. Check every possible core coloring.
    valid = [bits for bits in product(range(2), repeat=n)
             if all(bits[a] != bits[b] for a, b, _ in triples)]
    assert len(valid) == (2 if n % 2 == 0 else 0)
    assert ((n - 1) % 2 != 0) == bool(valid)


def ring(draw, cx, n, frame):
    def polar(index, radius):
        angle = 2 * pi * index / n - pi / 2
        return cx + radius * cos(angle), 215 + radius * sin(angle)

    # Pause on the result, then retract the private vertices for the loop.
    spread = ease(frame / 15) * (1 - ease((frame - 86) / 10))
    progress = min(n, max(0, (frame - 17) / 9))
    active = ease((frame - 11) / 6) * (1 - ease((frame - 82) / 9))
    verdict = ease((progress - n + 0.6) / 0.6) * active
    outcome = MINT if n % 2 == 0 else CORAL
    points = [polar(i, 95) for i in range(n)]
    triples = cycle(n)
    labels = (MINT, HONEY)

    for a, b, _ in triples:
        start, end = points[a], points[b]
        private = mix(mix(start, end, 0.5), polar(a + 0.5, 120), spread)
        points.append(private)
        triangle = [start, private, end]
        hull(draw, triangle, 12, mix(INK, EDGE, spread * 0.87))
        hull(draw, triangle, 10.6, mix(INK, FILL, spread))

    for a, b, c in triples:
        start, end, private = points[a], points[b], points[c]
        segment(draw, start, end, 2.5, EDGE)
        if spread:
            diamond(draw, private, 7 * spread, mix(INK, PAPER, spread))
        if progress <= a or not active:
            continue
        amount = ease(progress - a)
        head = mix(start, end, amount)
        # On an odd cycle the closing edge joins equal-colored endpoints.
        color = outcome if b == 0 else labels[b % 2]
        segment(draw, start, head, 4.5, mix(EDGE, color, active))
        if amount < 1:
            dot(draw, head, 5, PAPER)

    for i, point in enumerate(points[:n]):
        arrival = active * ease((progress - i + 0.27) / 0.27)
        color = mix(MUTED, labels[i % 2], arrival)
        if i == 0 or (i == n - 1 and n % 2):
            dot(draw, point, 14 + 4 * verdict, mix(INK, outcome, verdict))
        dot(draw, point, 14, INK)
        dot(draw, point, 10.5, color)
    label(draw, (cx, 201), str(n), NUMBER)
    label(draw, (cx, 236), "triples" if spread > 0.4 else "edges", UNITS, MUTED)
    status = "Even cycle  ·  obligatory" if n % 2 == 0 else "Odd cycle  ·  avoidable"
    label(draw, (cx, 389), status, RESULT, mix(MUTED, outcome, verdict))


def render(frame):
    image = Image.new("RGB", (WIDTH * SCALE, HEIGHT * SCALE), INK)
    draw = ImageDraw.Draw(image)
    label(draw, (32, 30), "Can the colors alternate?", HEADER, anchor="lm")
    dot(draw, (513, 32), 7, MUTED)
    label(draw, (530, 31), "Shared vertex", KEY, anchor="lm")
    diamond(draw, (679, 32), 8, PAPER)
    label(draw, (696, 31), "Private vertex", KEY, anchor="lm")
    segment(draw, (32, 61), (808, 61), 1, LINE)
    segment(draw, (420, 83), (420, 401), 1, LINE)
    ring(draw, 210, 5, frame)
    ring(draw, 630, 6, frame)
    return image.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)


def main():
    for n in (5, 6):
        check_cycle(n)
    # Use one palette across the entire loop to keep stationary type steady.
    swatches = [mix(INK, c, t / 30) for c in
                (PAPER, MUTED, LINE, EDGE, FILL, MINT, HONEY, CORAL)
                for t in range(1, 31)] + [INK]
    palette = Image.new("P", (1, 1))
    palette.putpalette(bytes(x for rgb in swatches for x in rgb))
    # Put the two completed rings first for readers with motion disabled.
    frames = [render((i + 71) % 96).quantize(palette=palette, dither=Image.Dither.NONE)
              for i in range(96)]
    frames[0].save(Path(__file__).with_name("motion.gif"), save_all=True,
                   append_images=frames[1:], duration=80, loop=0, disposal=1,
                   optimize=False)


if __name__ == "__main__":
    main()
