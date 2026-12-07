# Game Blending with Markov Chains

Blends **Super Mario Bros.**, **Sonic the Hedgehog** and **Pac-Man** levels.

## Method

I built the input levels in `levels/` (`.txt` and `.png`) by hand, keeping the features I liked most from
each game: pipes, bricks and ? blocks from Mario, palm trees and rings from Sonic, and the maze, pellets and
ghosts from Pac-Man. Each tile is mapped to a shared set of types (solid, empty, hazard, collectible, special),
and a Markov chain trained on each game predicts every tile from its neighbours to the left, below and
below-left. To blend games, their chains are mixed using smooth weight fields, or one game is placed inside
another, and each tile type is drawn in a chosen game's style, such as Mario's sky over Sonic's ground. I think
the Sonic loop is cool, but it is too large for a local chain to learn, so it is added after sampling, along
with fixes for broken Mario pipes.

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
