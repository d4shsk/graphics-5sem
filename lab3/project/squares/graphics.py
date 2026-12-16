import numpy as np
import pygame
import pygame.gfxdraw


class Origin:
    def __init__(self, x0: int, y0: int):
        self.x0 = x0
        self.y0 = y0


class Unit:
    def __init__(self, pixels: int):
        self.pixels = pixels


class ReferenceFrame:
    def __init__(self, origin: Origin, ux: Unit, uy: Unit):
        self.O = origin
        self.UX = ux
        self.UY = uy


def get_x(rf: ReferenceFrame, x: float) -> int:
    return int(round(rf.UX.pixels * x + rf.O.x0))


def get_y(rf: ReferenceFrame, y: float) -> int:
    return int(round(-rf.UY.pixels * y + rf.O.y0))


def get_length(unit: Unit, dl: float) -> int:
    return int(round(unit.pixels * dl))


class Drawer:
    def __init__(self, res_x: int, res_y: int, color_depth: int, rf: ReferenceFrame):
        self.res_x = res_x
        self.res_y = res_y
        self.color_depth = color_depth
        self.rf = rf
        self.__color = (0, 0, 0)
        self.screen = None
        self.font = None

    def initialize(self, caption: str):
        pygame.init()
        self.screen = pygame.display.set_mode((self.res_x, self.res_y), 0, self.color_depth)
        pygame.display.set_caption(caption)
        self.font = pygame.font.SysFont(None, 24)
        self.screen.fill((255, 255, 255))

    @property
    def color(self):
        return self.__color

    @color.setter
    def color(self, color: tuple):
        self.__color = color

    def draw_text(self, x: float, y: float, text: str):
        ix = get_x(self.rf, x)
        iy = get_y(self.rf, y)
        surface = self.font.render(text, True, self.__color)
        self.screen.blit(surface, (ix, iy))

    def draw_line(self, x1: float, y1: float, x2: float, y2: float, width: int = 1):
        ix1, iy1 = get_x(self.rf, x1), get_y(self.rf, y1)
        ix2, iy2 = get_x(self.rf, x2), get_y(self.rf, y2)
        if width <= 1:
            pygame.gfxdraw.line(self.screen, ix1, iy1, ix2, iy2, self.__color)
        else:
            pygame.draw.line(self.screen, self.__color, (ix1, iy1), (ix2, iy2), width)

    def draw_polygon(self, points: np.matrix, width: int = 1):
        arr = np.asarray(points)
        coords = [(get_x(self.rf, float(p[0])), get_y(self.rf, float(p[1]))) for p in arr]
        if width <= 1:
            pygame.gfxdraw.aapolygon(self.screen, coords, self.__color)
        else:
            pygame.draw.polygon(self.screen, self.__color, coords, width)

    def draw_point(self, x: float, y: float, radius: int = 4):
        ix, iy = get_x(self.rf, x), get_y(self.rf, y)
        pygame.gfxdraw.filled_circle(self.screen, ix, iy, radius, self.__color)
        pygame.gfxdraw.aacircle(self.screen, ix, iy, radius, self.__color)

    def draw_axes(self, x_min: float, x_max: float, y_min: float, y_max: float):
        self.draw_line(x_min, 0.0, x_max, 0.0, 2)
        self.draw_line(0.0, y_min, 0.0, y_max, 2)
        self.draw_text(-0.22, -0.05, "O")
