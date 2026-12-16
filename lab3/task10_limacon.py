import math
import sys
import numpy as np
import pygame


def main():
    a = 95.0
    b = 75.0
    thetas = np.linspace(0.0, 2.0 * math.pi, 1000)

    pygame.init()
    screen = pygame.display.set_mode((700, 600))
    pygame.display.set_caption("Задача 10: Улитка Паскаля")
    font = pygame.font.SysFont(None, 24)

    cx, cy = 260, 300
    pts = []
    for theta in thetas:
        r = b + 2.0 * a * math.cos(theta)
        x = r * math.cos(theta)
        y = r * math.sin(theta)
        pts.append((int(cx + x), int(cy - y)))

    screen.fill((255, 255, 255))
    pygame.draw.line(screen, (190, 190, 190), (40, cy), (660, cy), 1)
    pygame.draw.line(screen, (190, 190, 190), (cx, 40), (cx, 560), 1)
    pygame.draw.aalines(screen, (30, 90, 210), True, pts)

    screen.blit(font.render("r = b + 2*a*cos(theta), a = 95, b = 75", True, (30, 30, 30)), (30, 20))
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
