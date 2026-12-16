import sys
import numpy as np
import pygame


def main():
    L = np.array([
        [5, 1],
        [5, 2],
        [3, 2],
    ], dtype=float)
    T = np.array([[2, 0], [0, 2]], dtype=float)

    L_scaled = L * 100.0
    L_new = L_scaled @ T

    print("Исходный треугольник L:\n", L)
    print("Масштабированный треугольник L* (масштаб x100):\n", L_new)

    pygame.init()
    screen = pygame.display.set_mode((900, 550))
    pygame.display.set_caption("Задача 9: Масштабирование треугольника")
    font = pygame.font.SysFont(None, 24)

    k = 0.78
    ox, oy = 50, 490
    to_px = lambda pt: (int(ox + pt[0] * k), int(oy - pt[1] * k))

    screen.fill((255, 255, 255))
    pygame.draw.line(screen, (190, 190, 190), (30, oy), (870, oy), 1)
    pygame.draw.line(screen, (190, 190, 190), (ox, 30), (ox, 520), 1)

    pygame.draw.polygon(screen, (30, 90, 210), [to_px(p) for p in L_scaled], 3)
    pygame.draw.polygon(screen, (210, 40, 40), [to_px(p) for p in L_new], 3)

    screen.blit(font.render("Исходный треугольник L", True, (30, 90, 210)), (30, 20))
    screen.blit(font.render("Масштабированный треугольник L* (x2)", True, (210, 40, 40)), (30, 46))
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
