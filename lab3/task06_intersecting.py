import sys
import numpy as np
import pygame


def main():
    L = np.array([
        [-0.5, 1.5],
        [3.0, -2.0],
        [-1.0, -1.0],
        [3.0, 5.0 / 3.0],
    ], dtype=float)
    T = np.array([[1, 2], [1, -3]], dtype=float)

    L_scaled = L * 100.0
    L_new = L_scaled @ T

    print("Исходная L:\n", L)
    print("L * 100:\n", L_scaled)
    print("(L * 100) @ T:\n", L_new)

    pygame.init()
    screen = pygame.display.set_mode((800, 700))
    pygame.display.set_caption("Задача 6: Пересекающиеся отрезки")
    font = pygame.font.SysFont(None, 24)

    k = 0.34
    ox, oy = 320, 470
    to_px = lambda pt: (int(ox + pt[0] * k), int(oy - pt[1] * k))

    screen.fill((255, 255, 255))
    pygame.draw.line(screen, (190, 190, 190), (40, oy), (760, oy), 1)
    pygame.draw.line(screen, (190, 190, 190), (ox, 40), (ox, 660), 1)

    pygame.draw.line(screen, (30, 90, 210), to_px(L_scaled[0]), to_px(L_scaled[1]), 3)
    pygame.draw.line(screen, (30, 90, 210), to_px(L_scaled[2]), to_px(L_scaled[3]), 3)
    pygame.draw.line(screen, (210, 40, 40), to_px(L_new[0]), to_px(L_new[1]), 3)
    pygame.draw.line(screen, (210, 40, 40), to_px(L_new[2]), to_px(L_new[3]), 3)

    screen.blit(font.render("Исходные отрезки (L * 100)", True, (30, 90, 210)), (30, 20))
    screen.blit(font.render("Преобразованные отрезки L*", True, (210, 40, 40)), (30, 46))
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
