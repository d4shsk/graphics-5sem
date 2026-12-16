import math as m
import sys
import numpy as np
import pygame
from pygame.locals import QUIT

import squares.graphics as g
import squares.transform as t


def main():
    origin = g.Origin(80, 560)
    ux = g.Unit(60)
    uy = g.Unit(60)
    rf = g.ReferenceFrame(origin, ux, uy)

    drawer = g.Drawer(800, 620, 32, rf)
    drawer.initialize("Square Funnel")

    drawer.color = (30, 50, 220)
    drawer.draw_axes(-0.2, 11.0, -0.2, 8.5)

    L = np.matrix([
        [2.0, 0.5, 1.0],
        [8.0, 0.5, 1.0],
        [8.0, 6.5, 1.0],
        [2.0, 6.5, 1.0],
    ])

    xc = float(np.mean(L[:, 0]))
    yc = float(np.mean(L[:, 1]))

    alpha = m.pi / 64.0
    sx, sy = 0.95, 0.95
    step_matrix = (
        t.translate(-xc, -yc)
        * t.scale(sx, sy)
        * t.rotate(alpha)
        * t.translate(xc, yc)
    )

    drawer.color = (0, 0, 0)
    drawer.draw_polygon(L, 2)
    drawer.draw_point(xc, yc, 5)

    drawer.color = (220, 40, 30)
    curr = L.copy()
    for _ in range(50):
        curr = curr * step_matrix
        drawer.draw_polygon(curr, 1)

    fps = 30
    clock = pygame.time.Clock()
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
        clock.tick(fps)
        pygame.display.update()


if __name__ == "__main__":
    main()
