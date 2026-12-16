import sys
import numpy as np
import pygame


def main():
    L = np.array([
        [3, -1],
        [4, 1],
        [2, 1],
    ], dtype=float)
    T = np.array([[0, 1], [-1, 0]], dtype=float)

    L_scaled = L * 100.0
    L_new = L_scaled @ T

    print("Исходный треугольник L:\n", L)
    print("Повёрнутый треугольник L* (масштаб x100):\n", L_new)

    pygame.init()
    screen = pygame.display.set_mode((800, 650))
    pygame.display.set_caption("Задача 7: Поворот треугольника на 90°")
    font = pygame.font.SysFont(None, 24)

    ox, oy = 300, 500
    to_px = lambda pt: (int(ox + pt[0]), int(oy - pt[1]))

    screen.fill((255, 255, 255))
    pygame.draw.line(screen, (190, 190, 190), (40, oy), (760, oy), 1)
    pygame.draw.line(screen, (190, 190, 190), (ox, 40), (ox, 610), 1)

    pygame.draw.polygon(screen, (30, 90, 210), [to_px(p) for p in L_scaled], 3)
    pygame.draw.polygon(screen, (210, 40, 40), [to_px(p) for p in L_new], 3)

    screen.blit(font.render("Исходный треугольник (L * 100)", True, (30, 90, 210)), (30, 20))
    screen.blit(font.render("Поворот на 90° против часовой стрелки (L*)", True, (210, 40, 40)), (30, 46))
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
