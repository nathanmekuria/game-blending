import argparse
from pathlib import Path

from gameblend.config import GAMES, LEVELS, NAMES, OUTPUT, PAIRS, SWEEP, THREE_WAY
from gameblend.generate import blend
from gameblend.levels import load, to_buckets
from gameblend.markov import MarkovChain
from gameblend.metrics import summary
from gameblend.render import label, render, stack


def parse_args():
    parser = argparse.ArgumentParser(description="Blend game levels with shared-language Markov chains.")
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--out", type=Path, default=OUTPUT)
    return parser.parse_args()


class Writer:
    def __init__(self, out, training):
        self.out, self.training, self.rows = out, training, []
        (out / "levels").mkdir(parents=True, exist_ok=True)

    def level(self, name, level):
        tiles, _, buckets = level
        text = "\n".join(map("".join, tiles)) + "\n\n" + "\n".join(map("".join, buckets)) + "\n"
        (self.out / "levels" / f"{name}.txt").write_text(text)
        render(level, 1).save(self.out / "levels" / f"{name}.png")
        self.rows.append(summary(name, level, self.training))

    def image(self, name, image):
        image.save(self.out / f"{name}.png")

    def metrics(self):
        header = "S=solid E=empty H=hazard C=collectible P=special, novelty=unseen 3x3 patterns\n\n"
        (self.out / "metrics.txt").write_text(header + "\n".join(self.rows) + "\n")


def main():
    args = parse_args()
    levels = {game: load(game) for game in GAMES}
    chains = {game: MarkovChain(game, levels[game]) for game in GAMES}
    training = [to_buckets(game, level) for game in GAMES for level in levels[game]]
    writer = Writer(args.out, training)

    for game in GAMES:
        for index, level in enumerate(levels[game], start=1):
            tiles = [list(row) for row in level]
            level = (tiles, [[game] * len(row) for row in tiles])
            render(level, pose=index - 1).save(LEVELS / f"{game}_{index}.png")

    for (a, b), settings in PAIRS.items():
        name, title = f"blend_{a}_{b}", f"{NAMES[a]} + {NAMES[b]}"
        level = blend([chains[a], chains[b]], seed=args.seed, **settings)
        writer.level(name, level)
        writer.image(name, label(render(level), title))
        rows = []
        for weight in SWEEP:
            level = blend([chains[a], chains[b]], (weight, 1 - weight), seed=args.seed + 1)
            writer.level(f"sweep_{a}_{b}_{round(weight * 100)}", level)
            rows.append(label(render(level, 2), f"{weight:.0%} {NAMES[a]} / {1 - weight:.0%} {NAMES[b]}", 32))
        writer.image(f"sweep_{a}_{b}", stack(rows))

    level = blend([chains[g] for g in GAMES], seed=args.seed, **THREE_WAY)
    writer.level("blend_mario_sonic_pacman", level)
    writer.image("blend_mario_sonic_pacman", label(render(level), "Mario + Sonic + Pac-Man"))
    writer.metrics()
    print("\n".join(writer.rows))
    print(f"\nWrote {args.out}")


if __name__ == "__main__":
    main()
