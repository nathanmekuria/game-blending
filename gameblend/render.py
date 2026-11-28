import random
from collections import Counter

from PIL import Image, ImageDraw, ImageFont

from . import actors, scenery
from .config import H, SKY, TS
from .sprites import tile_sprite

OPEN = "-~_"

WALL = (33, 33, 255)
FONTS = (("/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
         ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))


def draw_wall(draw, tiles, games, x, y):
    def wall(dx, dy):
        nx, ny = x + dx, y + dy
        if not (0 <= nx < len(tiles[0]) and 0 <= ny < H):
            return True
        return games[ny][nx] == "pacman" and tiles[ny][nx] == "W"
    px, py, inset = x * TS, y * TS, 3
    edges = {(0, -1): [px, py + inset, px + TS - 1, py + inset],
             (0, 1): [px, py + TS - 1 - inset, px + TS - 1, py + TS - 1 - inset],
             (-1, 0): [px + inset, py, px + inset, py + TS - 1],
             (1, 0): [px + TS - 1 - inset, py, px + TS - 1 - inset, py + TS - 1]}
    for direction, line in edges.items():
        if not wall(*direction):
            draw.line(line, fill=WALL, width=2)


def decorate(img, draw, tiles, games, pose):
    rng = random.Random(len(tiles[0]) * 13 + H)
    actors.draw_loops(img, tiles, games)
    scenery.mario_scenery(img, tiles, games, rng)
    scenery.palms(img, tiles, games, rng)
    actors.place_characters(img, tiles, games, pose)
    actors.place_pacman(img, draw, tiles, games, rng)


def render(level, scale=3, pose=0):
    tiles, games = level[0], level[1]
    width = len(tiles[0])
    img = Image.new("RGB", (width * TS, H * TS))
    draw = ImageDraw.Draw(img)
    backdrop = scenery.sonic_backdrop(width * TS, H * TS, width)
    sky = Counter(g for row_t, row_g in zip(tiles, games) for t, g in zip(row_t, row_g) if t in OPEN)
    main = sky.most_common(1)[0][0] if sky else games[0][0]
    for y in range(H):
        for x in range(width):
            game, tile, box = games[y][x], tiles[y][x], (x * TS, y * TS, x * TS + TS, y * TS + TS)
            behind = "pacman" if game == "pacman" else next(
                (games[yy][x] for yy in range(y, -1, -1) if tiles[yy][x] in OPEN), main)
            if behind == "sonic":
                img.paste(backdrop.crop(box), box[:2])
            else:
                draw.rectangle([box[0], box[1], box[2] - 1, box[3] - 1], fill=SKY[behind])
            if game == "pacman" and tile == "W":
                draw_wall(draw, tiles, games, x, y)
            sprite = tile_sprite(game, tile, x, y)
            if sprite:
                img.paste(sprite, box[:2], sprite)
    decorate(img, draw, tiles, games, pose)
    return img.resize((img.width * scale, img.height * scale), Image.NEAREST)


def font(size, bold=False):
    for regular, heavy in FONTS:
        try:
            return ImageFont.truetype(heavy if bold else regular, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


def label(img, text, height=44):
    out = Image.new("RGB", (img.width, img.height + height), (255, 255, 255))
    out.paste(img, (0, 0))
    draw = ImageDraw.Draw(out)
    bold = font(height // 2, bold=True)
    draw.text(((img.width - draw.textlength(text, font=bold)) / 2, img.height + height // 6), text,
              fill=(20, 20, 20), font=bold)
    return out


def stack(images):
    out = Image.new("RGB", (max(i.width for i in images), sum(i.height for i in images)), (255, 255, 255))
    y = 0
    for image in images:
        out.paste(image, (0, y))
        y += image.height
    return out
