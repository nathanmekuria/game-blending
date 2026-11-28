# Game Blending with Markov Chains

Blends **Super Mario Bros.**, **Sonic the Hedgehog** and **Pac-Man** levels.

## Method

I made the input levels (`levels/`, as `.txt` and `.png`) by hand, picking the features I found most
characteristic of each game: Mario's pipes, bricks and ? blocks, Sonic's palms and rings, and Pac-Man's maze,
pellets and ghosts. Every tile is mapped to a shared language (Solid, Empty, Hazard, Collectible, Special),
and one Markov chain per game learns to predict each tile from the tiles to its left, below and below-left.
Blends mix the chains with smooth weight fields, or inset one game inside another, and each tile type is drawn
by a chosen game, for example Mario sky over Sonic ground. I think the Sonic loop is cool, but a local chain
cannot learn a shape that large, so it is inserted after sampling; broken Mario pipes are repaired the same way.

## Run with Docker

```bash
docker build -t gameblend .
docker run --rm -v "$PWD/output:/app/output" gameblend
```

Outputs: blends, sweeps and metrics in `output/`, and every generated level as `.txt` and `.png` in
`output/levels/`. Use `--seed N` for a different set of blends.

## Run locally

```bash
pip install -r requirements.txt
python main.py
```

## References

Markov chain implementation based on
[PCGML-Book/Mariolike-Markov-Level-Generation](https://github.com/PCGML-Book/Mariolike-Markov-Level-Generation).
