import numpy as np

from .config import H, INSET


def smooth_noise(rng, width, cell_x=10, cell_y=6):
    grid = rng.random((H // cell_y + 2, width // cell_x + 2))
    ys = np.linspace(0, grid.shape[0] - 1.001, H)
    xs = np.linspace(0, grid.shape[1] - 1.001, width)
    y0, x0 = ys.astype(int), xs.astype(int)
    fy, fx = (ys - y0)[:, None], (xs - x0)[None, :]
    top = grid[y0][:, x0] * (1 - fx) + grid[y0][:, x0 + 1] * fx
    bottom = grid[y0 + 1][:, x0] * (1 - fx) + grid[y0 + 1][:, x0 + 1] * fx
    return top * (1 - fy) + bottom * fy


def mix(rng, weights, width, sharp=4.0):
    fields = np.stack([(0.25 + smooth_noise(rng, width)) * w for w in weights]) ** sharp
    return fields / (fields.sum(0, keepdims=True) + 1e-9)


def inset_mask(width):
    left, right, top = INSET
    mask = np.zeros((H, width), bool)
    mask[top:, int(width * left):int(width * right)] = True
    return mask


def inset(rng, weights, width):
    mask = inset_mask(width)
    outer = mix(rng, weights[:-1], width) * ~mask
    return np.concatenate([outer, mask[None].astype(float)])


def fields(rng, weights, width, layout):
    return inset(rng, weights, width) if layout == "inset" else mix(rng, weights, width)
