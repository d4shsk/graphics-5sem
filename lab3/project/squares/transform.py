import math as m
import numpy as np


def translate(dx: float, dy: float):
    return np.matrix([
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
        [dx, dy, 1.0],
    ])


def scale(sx: float, sy: float):
    return np.matrix([
        [sx, 0.0, 0.0],
        [0.0, sy, 0.0],
        [0.0, 0.0, 1.0],
    ])


def rotate(angle: float):
    cs = m.cos(angle)
    sn = m.sin(angle)
    return np.matrix([
        [cs, sn, 0.0],
        [-sn, cs, 0.0],
        [0.0, 0.0, 1.0],
    ])
