import sys
import numpy as np
import pygame


def slope(p1, p2):
    return (p2[1] - p1[1]) / (p2[0] - p1[0])


def main():
    L = np.array([
        [50, 100],
        [250, 200],
        [50, 200],
        [250, 300],
    ], dtype=float)
    T = np.array([[1, 2], [3, 1]], dtype=float)
    L_new = L @ T

    k1_init = slope(L[0], L[1])
    k2_init = slope(L[2], L[3])
    k1_new = slope(L_new[0], L_new[1])
    k2_new = slope(L_new[2], L_new[3])

    print(f"Начальные наклоны: k1 = {k1_init:.4f}, k2 = {k2_init:.4f}")
    print(f"Конечные наклоны:  k1* = {k1_new:.4f}, k2* = {k2_new:.4f}")

    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Задача 5: Параллельные отрезки")
    font = pygame.font.SysFont(None, 24)

    scale = 0.55
    ox, oy = 60, 540
    to_px = lambda pt: (int(ox + pt[0] * scale), int(oy - pt[1] * scale))

    screen.fill((255, 255, 255))
    pygame.draw.line(screen, (190, 190, 190), (40, oy), (760, oy), 1)
    pygame.draw.line(screen, (190, 190, 190), (ox, 40), (ox, 560), 1)

    pygame.draw.line(screen, (30, 90, 210), to_px(L[0]), to_px(L[1]), 3)
    pygame.draw.line(screen, (30, 90, 210), to_px(L[2]), to_px(L[3]), 3)
    pygame.draw.line(screen, (210, 40, 40), to_px(L_new[0]), to_px(L_new[1]), 3)
    pygame.draw.line(screen, (210, 40, 40), to_px(L_new[2]), to_px(L_new[3]), 3)

    screen.blit(font.render(f"Исходные отрезки: k1 = {k1_init:.3f}, k2 = {k2_init:.3f}", True, (30, 90, 210)), (30, 20))
    screen.blit(font.render(f"После преобразования: k1* = {k1_new:.3f}, k2* = {k2_new:.3f}", True, (210, 40, 40)), (30, 48))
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
