import random

import numpy as np

from .config import (BUCKET, COLLECT, EMPTY, FLOAT, GROUND, H, HAZARD, RESTYLE, RING_SHARE,
                     SHARPNESS, SOLID, WIDTH)
from .fields import fields, mix
from .markov import contexts
from .setpieces import fix_pipes, place_loop, surface

CONFIDENCE = (1.0, 0.4, 0.1, 0.03, 0.01)


def restyle(game, bucket, grounded, above, roll):
    if game == "mario" and bucket == SOLID:
        return "X" if grounded else "S"
    if game == "sonic" and bucket == SOLID:
        return "G" if above != SOLID else "D"
    if game == "sonic" and bucket == HAZARD and roll < 0.4:
        return "^"
    return RESTYLE[game][bucket]


def sample_layout(chains, structure, rng, width):
    tiles, games, buckets = ([[None] * width for _ in range(H)] for _ in range(3))
    for y in range(H - 1, -1, -1):
        for x in range(width):
            options = contexts(buckets, x, y)
            votes = [(chain, *chain.distribution(options)) for chain in chains]
            weights = [structure[i, y, x] * CONFIDENCE[depth] + 1e-6 for i, (_, depth, _) in enumerate(votes)]
            chain, _, dist = rng.choices(votes, weights=weights)[0]
            tile = rng.choices(list(dist), weights=[count ** SHARPNESS for count in dist.values()])[0]
            tiles[y][x], games[y][x], buckets[y][x] = tile, chain.game, BUCKET[chain.game][tile]
    return tiles, games, buckets


def kind(buckets, x, y):
    if buckets[y][x] != SOLID:
        return buckets[y][x]
    return GROUND if all(buckets[yy][x] == SOLID for yy in range(y, H)) else FLOAT


def apply_style(level, names, field, style, background, inner, rng):
    tiles, games, buckets = level
    for y in range(H):
        for x in range(len(tiles[0])):
            if games[y][x] == inner:
                continue
            bucket = buckets[y][x]
            game = background if bucket == EMPTY else style.get(kind(buckets, x, y)) \
                or names[int(np.argmax(field[:, y, x]))]
            if game == "sonic" and bucket == COLLECT and rng.random() >= RING_SHARE:
                game, bucket = background, EMPTY
            if game != games[y][x] or bucket != buckets[y][x]:
                above = buckets[y - 1][x] if y else EMPTY
                tile = restyle(game, bucket, kind(buckets, x, y) == GROUND, above, rng.random())
                tiles[y][x], games[y][x], buckets[y][x] = tile, game, BUCKET[game][tile]
    return level


def blend(chains, structure, style=None, layout="mix", seed=0, width=WIDTH):
    rng, noise = random.Random(seed), np.random.default_rng(seed)
    names, style = [chain.game for chain in chains], style or {}
    inner = names[-1] if layout == "inset" else None
    outer = structure[:-1] if inner else structure
    background = style.get(EMPTY) or names[int(np.argmax(outer))]
    level = sample_layout(chains, fields(noise, structure, width, layout), rng, width)
    level = apply_style(level, names, mix(noise, tuple(outer) + (0,) * bool(inner), width), style, background, inner, rng)
    level = surface(fix_pipes(level))
    if any(n == "sonic" and w > 0 for n, w in zip(names, structure)) or "sonic" in style.values():
        level = place_loop(level, rng, background)
    return level
