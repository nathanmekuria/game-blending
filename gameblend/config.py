from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPRITES = ROOT / "sprites"
LEVELS = ROOT / "levels"
OUTPUT = ROOT / "output"

H = 14
TS = 16
WIDTH = 32
OOB = "#"

SOLID, EMPTY, HAZARD, COLLECT, SPECIAL = "S", "E", "H", "C", "P"
BUCKETS = (SOLID, EMPTY, HAZARD, COLLECT, SPECIAL)

GAMES = ("mario", "sonic", "pacman")
NAMES = {"mario": "Mario", "sonic": "Sonic", "pacman": "Pac-Man"}

BUCKET = {
    "mario": {"X": SOLID, "S": SOLID, "<": SOLID, ">": SOLID, "[": SOLID, "]": SOLID,
              "-": EMPTY, "E": HAZARD, "o": COLLECT, "?": SPECIAL},
    "sonic": {"G": SOLID, "D": SOLID, "T": SOLID, "L": SOLID, "~": EMPTY, "|": EMPTY,
              "*": EMPTY, "^": HAZARD, "e": HAZARD, "R": COLLECT},
    "pacman": {"W": SOLID, "_": EMPTY, "#": SPECIAL, "g": HAZARD, ".": COLLECT, "O": SPECIAL},
}

BACKGROUND = {"mario": "-", "sonic": "~", "pacman": "_"}

RESTYLE = {
    "mario": {SOLID: "S", EMPTY: "-", HAZARD: "E", COLLECT: "o", SPECIAL: "?"},
    "sonic": {SOLID: "D", EMPTY: "~", HAZARD: "e", COLLECT: "R", SPECIAL: "R"},
    "pacman": {SOLID: "W", EMPTY: "_", HAZARD: "g", COLLECT: ".", SPECIAL: "O"},
}

SKY = {"mario": (92, 148, 252), "sonic": (44, 22, 167), "pacman": (0, 0, 0)}

TILES = {
    "mario": {"X": "ground", "S": "brick", "?": "question", "E": "goomba", "o": "coin",
              "<": "pipe_top_left", ">": "pipe_top_right", "[": "pipe_left", "]": "pipe_right"},
    "sonic": {"G": "grass", "D": "dirt", "T": "platform", "R": "ring", "^": "spikes", "e": "badnik"},
    "pacman": {".": "pellet", "O": "power_pellet", "#": "door",
               "g": ("ghost_0", "ghost_1", "ghost_2", "ghost_3")},
}

GROUND, FLOAT = "ground", "float"
PLATFORMER = {EMPTY: "mario", GROUND: "sonic", FLOAT: "mario", SPECIAL: "mario", COLLECT: "sonic"}
MAZE = {EMPTY: "pacman", GROUND: "sonic", FLOAT: "sonic", COLLECT: "sonic", HAZARD: "pacman", SPECIAL: "pacman"}

PAIRS = {
    ("mario", "sonic"): {"structure": (0.8, 0.2), "style": PLATFORMER},
    ("mario", "pacman"): {"structure": (1.0, 1.0), "layout": "inset"},
    ("sonic", "pacman"): {"structure": (0.25, 0.75), "style": MAZE},
}
THREE_WAY = {"structure": (0.5, 0.5, 1.0), "style": PLATFORMER, "layout": "inset"}
INSET = (0.25, 0.75, 5)
RING_SHARE = 0.2
SHARPNESS = 1.25

SWEEP = (1.0, 0.75, 0.5, 0.25, 0.0)

POSES = ({"mario": "mario", "sonic": "sonic"}, {"mario": "mario_jump", "sonic": "sonic_run"})
JUMP_HEIGHT = 2
PIPE = "<>[]"
MAX_PIPE = 4
PIPE_GAP = 6

LOOP = ["..LLLL..",
        ".L....L.",
        "L......L",
        "L..RR..L",
        "L......L",
        "L......L"]
LOOP_GROUND = 95
