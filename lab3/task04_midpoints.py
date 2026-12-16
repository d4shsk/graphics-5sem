import sys
import numpy as np
import pygame


def main():
    L = np.array([[0, 100], [200, 300]], dtype=float)
    T = np.array([[1, 2], [3, 1]], dtype=float)
    L_new = L @ T

    mid_orig = L.mean(axis=0)
    mid_new = L_new.mean(axis=0)

    print("L:\n", L)
    print("L*:\n", L_new)
    print("Середина L:", mid_orig)
    print("Середина L*:", mid_new)

    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Задача 4: Отрезок и середины")
    font = pygame.font.SysFont(None, 24)

    scale = 0.55
    ox, oy = 70, 540
    to_px = lambda pt: (int(ox + pt[0] * scale), int(oy - pt[1] * scale))

    screen.fill((255, 255, 255))
    pygame.draw.line(screen, (190, 190, 190), (40, oy), (760, oy), 1)
    pygame.draw.line(screen, (190, 190, 190), (ox, 40), (ox, 560), 1)

    pygame.draw.line(screen, (30, 90, 210), to_px(L[0]), to_px(L[1]), 3)
    pygame.draw.line(screen, (210, 40, 40), to_px(L_new[0]), to_px(L_new[1]), 3)
    pygame.draw.line(screen, (30, 150, 60), to_px(mid_orig), to_px(mid_new), 2)

    pygame.draw.circle(screen, (30, 90, 210), to_px(mid_orig), 6)
    pygame.draw.circle(screen, (210, 40, 40), to_px(mid_new), 6)

    screen.blit(font.render(f"Исходный L, середина ({mid_orig[0]:.1f}, {mid_orig[1]:.1f})", True, (30, 90, 210)), (30, 20))
    screen.blit(font.render(f"Новый L*, середина ({mid_new[0]:.1f}, {mid_new[1]:.1f})", True, (210, 40, 40)), (30, 46))
    screen.blit(font.render("Отрезок между серединами", True, (30, 150, 60)), (30, 72))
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
