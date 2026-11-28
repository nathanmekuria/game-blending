from collections import Counter, defaultdict

from .config import BACKGROUND, H, OOB
from .levels import to_buckets


def band(y):
    return 0 if y >= H - 3 else 1 if y >= H // 2 else 2


def neighbours(buckets, x, y):
    def at(i, j):
        inside = 0 <= i < len(buckets[0]) and 0 <= j < H
        return buckets[j][i] if inside and buckets[j][i] is not None else OOB
    return at(x - 1, y), at(x, y + 1), at(x - 1, y + 1)


def contexts(buckets, x, y):
    left, below, below_left = neighbours(buckets, x, y)
    b = band(y)
    return [(b, left, below, below_left), (b, left, below), (b, below), (b,)]


class MarkovChain:
    def __init__(self, game, levels):
        self.game = game
        self.counts = defaultdict(Counter)
        for level in levels:
            buckets = to_buckets(game, level)
            for y in range(H):
                for x in range(len(level[0])):
                    for context in contexts(buckets, x, y):
                        self.counts[context][level[y][x]] += 1

    def distribution(self, options):
        for depth, context in enumerate(options):
            if context in self.counts:
                return depth, self.counts[context]
        return len(options), Counter({BACKGROUND[self.game]: 1})
