import sys
import numpy as np
import pygame


def main():
    L = np.array([[20, 30], [80, 60]], dtype=float)
    T = np.array([[1, 3], [4, 1]], dtype=float)
    L_new = L @ T

    print("Исходный отрезок L:\n", L)
    print("Преобразованный отрезок L*:\n", L_new)

    pygame.init()
    screen = pygame.display.set_mode((700, 500))
    pygame.display.set_caption("Задача 3: Преобразование отрезка")
    font = pygame.font.SysFont(None, 24)

    ox, oy = 80, 440
    to_px = lambda pt: (int(ox + pt[0]), int(oy - pt[1]))

    screen.fill((255, 255, 255))
    pygame.draw.line(screen, (190, 190, 190), (40, oy), (660, oy), 1)
    pygame.draw.line(screen, (190, 190, 190), (ox, 40), (ox, 470), 1)

    pygame.draw.line(screen, (30, 90, 210), to_px(L[0]), to_px(L[1]), 3)
    pygame.draw.line(screen, (210, 40, 40), to_px(L_new[0]), to_px(L_new[1]), 3)

    screen.blit(font.render("Исходный отрезок L", True, (30, 90, 210)), (40, 20))
    screen.blit(font.render("Преобразованный отрезок L* = L * T", True, (210, 40, 40)), (40, 48))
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
