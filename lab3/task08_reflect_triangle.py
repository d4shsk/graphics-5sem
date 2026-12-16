import sys
import numpy as np
import pygame


def main():
    L = np.array([
        [8, 1],
        [7, 3],
        [6, 2],
    ], dtype=float)
    T = np.array([[0, 1], [1, 0]], dtype=float)

    L_scaled = L * 100.0
    L_new = L_scaled @ T

    print("Исходный треугольник L:\n", L)
    print("Отражённый треугольник L* (масштаб x100):\n", L_new)

    pygame.init()
    screen = pygame.display.set_mode((750, 750))
    pygame.display.set_caption("Задача 8: Отражение треугольника относительно y = x")
    font = pygame.font.SysFont(None, 24)

    k = 0.75
    ox, oy = 60, 690
    to_px = lambda pt: (int(ox + pt[0] * k), int(oy - pt[1] * k))

    screen.fill((255, 255, 255))
    pygame.draw.line(screen, (190, 190, 190), (40, oy), (710, oy), 1)
    pygame.draw.line(screen, (190, 190, 190), (ox, 40), (ox, 710), 1)
    pygame.draw.line(screen, (120, 120, 120), to_px((0, 0)), to_px((850, 850)), 2)

    pygame.draw.polygon(screen, (30, 90, 210), [to_px(p) for p in L_scaled], 3)
    pygame.draw.polygon(screen, (210, 40, 40), [to_px(p) for p in L_new], 3)

    screen.blit(font.render("Исходный треугольник L", True, (30, 90, 210)), (30, 20))
    screen.blit(font.render("Отражённый треугольник L*", True, (210, 40, 40)), (30, 46))
    screen.blit(font.render("Прямая y = x", True, (100, 100, 100)), (30, 72))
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
