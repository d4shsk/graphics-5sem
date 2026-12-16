import sys
import pygame


def main():
    pygame.init()
    screen = pygame.display.set_mode((700, 500))
    pygame.display.set_caption("Задача 2: Графические примитивы")
    font = pygame.font.SysFont(None, 32)

    screen.fill((250, 250, 250))
    pygame.draw.circle(screen, (30, 120, 210), (200, 250), 90, 3)
    pygame.draw.circle(screen, (220, 140, 30), (200, 250), 25)
    pygame.draw.line(screen, (200, 40, 40), (350, 120), (620, 120), 4)
    pygame.draw.line(screen, (40, 160, 70), (350, 180), (620, 340), 3)
    pygame.draw.line(screen, (130, 40, 170), (350, 340), (620, 180), 3)

    screen.blit(font.render("Окружность", True, (30, 120, 210)), (135, 365))
    screen.blit(font.render("Линии разных цветов", True, (40, 130, 60)), (365, 365))
    screen.blit(font.render("Графические примитивы Pygame", True, (30, 30, 30)), (170, 40))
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
