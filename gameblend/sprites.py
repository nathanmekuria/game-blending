from functools import lru_cache

from PIL import Image

from .config import SPRITES, TILES


@lru_cache(maxsize=None)
def sprite(game, name):
    return Image.open(SPRITES / game / f"{name}.png").convert("RGBA")


def tile_sprite(game, tile, x, y):
    name = TILES[game].get(tile)
    if isinstance(name, tuple):
        name = name[(x * 7 + y * 3) % len(name)]
    return sprite(game, name) if name else None
