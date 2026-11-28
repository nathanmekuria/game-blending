from collections import Counter

from .config import BUCKETS


def windows(grid, k=3):
    for y in range(len(grid) - k + 1):
        for x in range(len(grid[0]) - k + 1):
            yield tuple(tuple(grid[y + j][x:x + k]) for j in range(k))


def densities(buckets):
    counts = Counter(b for row in buckets for b in row)
    total = sum(counts.values())
    return {b: counts[b] / total for b in BUCKETS}


def novelty(buckets, training):
    seen = {w for grid in training for w in windows(grid)}
    mine = list(windows(buckets))
    return sum(w not in seen for w in mine) / len(mine)


def summary(name, level, training):
    tiles, games, buckets = level
    shares = Counter(g for row in games for g in row)
    total = sum(shares.values())
    parts = [f"{b}={v:.2f}" for b, v in densities(buckets).items()]
    parts.append(f"novelty={novelty(buckets, training):.2f}")
    parts.append("style=" + ",".join(f"{g}:{c / total:.2f}" for g, c in sorted(shares.items())))
    return f"{name:34s} " + "  ".join(parts)
