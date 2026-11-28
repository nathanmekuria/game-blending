from .config import BACKGROUND, BUCKET, H, HAZARD, LOOP, MAX_PIPE, PIPE, PIPE_GAP, SOLID

PARTNER = {"<": (1, ">"), ">": (-1, "<"), "[": (1, "]"), "]": (-1, "[")}


def assign(level, x, y, tile, game):
    tiles, games, buckets = level
    tiles[y][x], games[y][x], buckets[y][x] = tile, game, BUCKET[game][tile]


def place_loop(level, rng, background, ground=H - 3):
    tiles, games, _ = level
    width, span, top = len(tiles[0]), len(LOOP[0]), ground - len(LOOP)
    for x, y in ((x, y) for y in range(H) for x in range(width) if tiles[y][x] == "L"):
        assign(level, x, y, "D", "sonic")
    share = lambda x: (sum(games[y][x + i] == "sonic" for y in range(top, H) for i in range(span)), rng.random())
    x0 = max(range(1, width - span), key=share)
    for i in range(span):
        column = [row[i] for row in LOOP] + ["G"] + ["D"] * (H - ground - 1)
        for y, tile in enumerate(column, start=top):
            if tile == ".":
                assign(level, x0 + i, y, BACKGROUND[background], background)
            else:
                assign(level, x0 + i, y, tile, "sonic")
    return drop_orphans(level)


def drop_orphans(level):
    tiles, _, buckets = level
    width = len(tiles[0])
    for y in range(H):
        for x in range(width):
            if is_pipe(level, x, y):
                dx, partner = PARTNER[tiles[y][x]]
                if not (0 <= x + dx < width and tiles[y][x + dx] == partner):
                    assign(level, x, y, "S", "mario")
    return level


def surface(level):
    tiles, games, buckets = level
    for y in range(H):
        for x in range(len(tiles[0])):
            if games[y][x] != "pacman" and buckets[y][x] == HAZARD and y + 1 < H and buckets[y + 1][x] != SOLID:
                assign(level, x, y, BACKGROUND[games[y][x]], games[y][x])
            if games[y][x] == "sonic" and tiles[y][x] in "GD":
                tiles[y][x] = "G" if y == 0 or buckets[y - 1][x] != SOLID else "D"
            elif games[y][x] == "mario" and tiles[y][x] == "S" and y >= H - 2:
                tiles[y][x] = "X"
    return level


def is_pipe(level, x, y):
    return level[1][y][x] == "mario" and level[0][y][x] in PIPE


def fix_pipes(level):
    tiles, games, buckets = level
    width, done, last = len(tiles[0]), set(), -PIPE_GAP
    for x in range(width):
        if x in done or not any(is_pipe(level, x, y) for y in range(H)):
            continue
        left = min(x, width - 2)
        top = min(y for y in range(H) for c in (left, left + 1) if is_pipe(level, c, y))
        bottom = top
        while bottom + 1 < H and (buckets[bottom + 1][left] != SOLID or is_pipe(level, left, bottom + 1)):
            bottom += 1
        top = min(max(top, bottom - MAX_PIPE + 1), max(0, bottom - 1))
        keep = left - last >= PIPE_GAP
        for y in range(H):
            for c in (left, left + 1):
                if is_pipe(level, c, y) and not (keep and top <= y <= bottom):
                    assign(level, c, y, "X" if y >= H - 2 else "-", "mario")
        done.update({left, left + 1})
        if keep:
            last = left
            for y in range(top, bottom + 1):
                assign(level, left, y, "<" if y == top else "[", "mario")
                assign(level, left + 1, y, ">" if y == top else "]", "mario")
    return level
