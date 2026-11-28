from .config import H, JUMP_HEIGHT, LOOP_GROUND, POSES, TS

OPEN = "-~_"
from .sprites import sprite


def components(tiles, games, kind, game):
    width, seen, groups = len(tiles[0]), set(), []
    for start in ((x, y) for y in range(H) for x in range(width)):
        if start in seen or tiles[start[1]][start[0]] != kind or games[start[1]][start[0]] != game:
            continue
        group, stack = [], [start]
        seen.add(start)
        while stack:
            x, y = stack.pop()
            group.append((x, y))
            for nx, ny in ((x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                if 0 <= nx < width and 0 <= ny < H and (nx, ny) not in seen \
                        and tiles[ny][nx] == kind and games[ny][nx] == game:
                    seen.add((nx, ny))
                    stack.append((nx, ny))
        groups.append(group)
    return groups


def draw_loops(img, tiles, games):
    loop, dirt, ring = sprite("sonic", "loop"), sprite("sonic", "dirt"), sprite("sonic", "ring")
    for group in components(tiles, games, "L", "sonic"):
        if len(group) < 6:
            for x, y in group:
                img.paste(dirt, (x * TS, y * TS), dirt)
            continue
        xs, ys = [x for x, _ in group], [y for _, y in group]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        while y1 + 1 < H and tiles[y1 + 1][(x0 + x1) // 2] not in "GDXSW#":
            y1 += 1
        left = ((x0 + x1 + 1) * TS // 2 - loop.width // 2) // TS * TS
        img.paste(loop, (left, (y1 + 1) * TS - LOOP_GROUND), loop)
        for x, y in ((x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)):
            if tiles[y][x] == "R" and games[y][x] == "sonic":
                img.paste(ring, (x * TS, y * TS), ring)


def stand(img, character, x, y, lift=0):
    img.paste(character, (x * TS + 8 - character.width // 2, (y + 1 - lift) * TS - character.height), character)


def place(img, tiles, games, game, floor, character, lift=0, inside_loop=False):
    width, mid = len(tiles[0]), len(tiles[0]) / 2
    free = lambda x, y: tiles[y][x] in OPEN and tiles[y][x - 1] not in "Eeg^" and tiles[y][x + 1] not in "Eeg^"
    looped = lambda x, y: any("L" in tiles[yy][x - 1:x + 2] for yy in range(max(0, y - 6), y))
    spots = [(looped(x, y) != inside_loop, abs(x - mid), x, y) for y in range(2, H - 1) for x in range(1, width - 1)
             if free(x, y) and tiles[y - 1][x] in OPEN and game in (None, games[y + 1][x]) and tiles[y + 1][x] in floor]
    if spots:
        stand(img, character, *min(spots)[2:], lift=lift)


def place_characters(img, tiles, games, pose):
    place(img, tiles, games, "sonic", "G", sprite("sonic", POSES[pose]["sonic"]), inside_loop=True)
    if any("mario" in row for row in games):
        place(img, tiles, games, None, "XS?G", sprite("mario", POSES[pose]["mario"]), lift=JUMP_HEIGHT * pose)


def place_pacman(img, draw, tiles, games, rng):
    width, placed = len(tiles[0]), []
    spots = [(x, y) for y in range(H) for x in range(width) if games[y][x] == "pacman" and tiles[y][x] in "._"]
    pacman = sprite("pacman", "pacman")
    for _ in range(2 if len(spots) > 25 else 1):
        free = [p for p in spots if all(abs(p[0] - q[0]) + abs(p[1] - q[1]) > 6 for q in placed)]
        if not free:
            break
        x, y = rng.choice(free)
        placed.append((x, y))
        draw.rectangle([x * TS, y * TS, x * TS + TS - 1, y * TS + TS - 1], fill=(0, 0, 0))
        img.paste(pacman, (x * TS, y * TS), pacman)
