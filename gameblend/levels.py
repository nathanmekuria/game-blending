from .config import BUCKET, H, LEVELS


def load(game):
    return [path.read_text().splitlines()[:H] for path in sorted(LEVELS.glob(f"{game}_*.txt"))]


def to_buckets(game, level):
    return [[BUCKET[game][tile] for tile in row] for row in level]
