import sys
import numpy as np
import pygame


def main():
    raw = input("Введите координаты точки x y (например 50 40): ").strip()
    x, y = map(float, raw.split()) if raw else (50.0, 40.0)

    P = np.array([[x, y]], dtype=float)
    T = np.array([[1, 3], [4, 1]], dtype=float)
    P_new = P @ T

    print(f"Исходная точка: ({P[0, 0]:.2f}, {P[0, 1]:.2f})")
    print(f"Новая точка:    ({P_new[0, 0]:.2f}, {P_new[0, 1]:.2f})")

    pygame.init()
    screen = pygame.display.set_mode((700, 500))
    pygame.display.set_caption("Задача 1: Преобразование точки")
    font = pygame.font.SysFont(None, 24)

    ox, oy = 120, 420
    to_px = lambda pt: (int(ox + pt[0]), int(oy - pt[1]))

    screen.fill((255, 255, 255))
    pygame.draw.line(screen, (180, 180, 180), (40, oy), (660, oy), 1)
    pygame.draw.line(screen, (180, 180, 180), (ox, 40), (ox, 460), 1)

    p1 = to_px(P[0])
    p2 = to_px(P_new[0])
    pygame.draw.circle(screen, (30, 90, 210), p1, 6)
    pygame.draw.circle(screen, (210, 40, 40), p2, 6)

    screen.blit(font.render(f"P({P[0,0]:.1f}, {P[0,1]:.1f})", True, (30, 90, 210)), (p1[0] + 10, p1[1] - 10))
    screen.blit(font.render(f"P*({P_new[0,0]:.1f}, {P_new[0,1]:.1f})", True, (210, 40, 40)), (p2[0] + 10, p2[1] - 10))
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
