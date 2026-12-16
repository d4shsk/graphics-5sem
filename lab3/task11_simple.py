import math
import sys
import numpy as np
import pygame


def main():
    X = np.array([
        [2, -2],
        [-2, -2],
        [-2, 2],
        [2, 2],
    ], dtype=float) * 100.0

    m = 0.9
    alpha = math.pi / 32.0
    cs, sn = math.cos(alpha), math.sin(alpha)
    T = np.array([[m, 0], [0, m]]) @ np.array([[cs, sn], [-sn, cs]])

    pygame.init()
    screen = pygame.display.set_mode((600, 600))
    pygame.display.set_caption("Задача 11 (часть 1): Вращение и масштабирование квадрата")

    cx, cy = 300, 300
    to_px = lambda pt: (int(cx + pt[0]), int(cy - pt[1]))

    screen.fill((255, 255, 255))
    curr = X.copy()
    for i in range(20):
        color = (0, 0, 0) if i == 0 else (210, 45, 45)
        pygame.draw.polygon(screen, color, [to_px(p) for p in curr], 2 if i == 0 else 1)
        curr = curr @ T

    pygame.display.flip()

    clock = pygame.time.Clock()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        clock.tick(30)


if __name__ == "__main__":
    main()
