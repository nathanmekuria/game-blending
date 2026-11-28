import math
import random

from PIL import Image, ImageDraw

from .config import H, SKY, TS
from .sprites import sprite

WATER_ROW = 9
FRONDS = [(-160, 22), (-130, 20), (-100, 14), (-70, 14), (-45, 20), (-15, 22), (-200, 18), (20, 18)]


def sonic_backdrop(width, height, seed):
    rng = random.Random(seed)
    img = Image.new("RGB", (width, height), SKY["sonic"])
    draw = ImageDraw.Draw(img)
    water = WATER_ROW * TS
    draw.rectangle([0, water, width, height], fill=(92, 120, 228))
    for _ in range(width // 6):
        x, y = rng.randrange(width), rng.randrange(water + 2, height)
        draw.line([x, y, x + rng.randint(3, 8), y], fill=(200, 216, 255))
    mountains, cloud = sprite("sonic", "mountains"), sprite("sonic", "cloud")
    for x in range(0, width, mountains.width):
        img.paste(mountains, (x, water - mountains.height), mountains)
    for x in range(rng.randint(0, 40), width, 110):
        img.paste(cloud, (x, rng.choice([4, 14, 26])), cloud)
    return img


def draw_palm(img, x, top, bottom):
    draw = ImageDraw.Draw(img)
    cx, cy = x * TS + 8, top * TS + 8
    for i, y in enumerate(range(cy, bottom * TS + TS, 4)):
        draw.rectangle([cx - 3, y, cx + 2, y + 3], fill=(206, 150, 64) if i % 2 else (132, 78, 30))
    for angle, length in FRONDS:
        ex = cx + length * math.cos(math.radians(angle))
        ey = cy + length * math.sin(math.radians(angle)) + 4
        mx, my = (cx + ex) / 2, (cy + ey) / 2 - 5
        draw.polygon([(cx, cy), (mx, my - 3), (ex, ey), (mx, my + 3)], fill=(56, 184, 40), outline=(16, 104, 24))
    draw.ellipse([cx - 4, cy - 2, cx + 3, cy + 5], fill=(110, 60, 20))


def palms(img, tiles, games, rng):
    width = len(tiles[0])
    sonic = lambda x, y, kinds: games[y][x] == "sonic" and tiles[y][x] in kinds
    for y in range(H):
        for x in range(width):
            if sonic(x, y, "*"):
                bottom = y
                while bottom + 1 < H and sonic(x, bottom + 1, "|~"):
                    bottom += 1
                draw_palm(img, x, y, bottom)
    last = -9
    for x in range(1, width - 1):
        for y in range(5, H):
            if sonic(x, y, "G") and x - last >= 7 and all(tiles[yy][x] in "-~" for yy in range(y - 5, y)) \
                    and not any(tiles[yy][xx] in "L*|" for yy in range(H) for xx in range(max(0, x - 4), min(width, x + 5))):
                if rng.random() < 0.5:
                    draw_palm(img, x, y - 5, y - 1)
                    last = x
                break


def mario_scenery(img, tiles, games, rng):
    width = len(tiles[0])
    cloud, hill = sprite("mario", "cloud"), sprite("mario", "hill")
    sky = lambda x, y: games[y][x] == "mario" and tiles[y][x] == "-"
    for y in range(1, 5):
        x = 0
        while x < width - 3:
            if all(sky(x + i, y) and sky(x + i, y + 1) for i in range(3)) and rng.random() < 0.12:
                img.paste(cloud, (x * TS, y * TS), cloud)
                x += 6
            x += 1
    span = -(-hill.width // TS)
    for x in range(0, width - span, 9):
        for y in range(H - 1, 1, -1):
            if all(games[y][x + i] == "mario" and tiles[y][x + i] == "X" and sky(x + i, y - 1)
                   and sky(x + i, y - 2) for i in range(span)) and rng.random() < 0.6:
                img.paste(hill, (x * TS, y * TS - hill.height), hill)
                break
