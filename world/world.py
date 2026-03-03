from math import sqrt

from pygame import draw, Rect, Surface

from .tile import Tile, TILE_PIXEL_SIZE

from ..datapacks import WorldData


class World:
    def __init__(self, data: WorldData):
        self.tw, self.th = data.w, data.h
        self.w = self.tw * TILE_PIXEL_SIZE[0]
        self.h = self.th * TILE_PIXEL_SIZE[1]
        self.size = self.w, self.h

        # Tile setup
        self.tiles: list[list[Tile]] = []
        for x in range(self.tw):
            col = []
            for y in range(self.th):
                col.append(Tile((x, y), data.tile_data[x][y]))
            self.tiles.append(col)

        # Surfaces
        self.buffer = Surface(self.size)
        for x in range(self.tw):
            for y in range(self.th):
                self.tiles[x][y].draw_sector(self.buffer)
        draw.rect(self.buffer, (0, 0, 0), Rect((0, 0), self.size), 1)


    # Utility
    def distance (self, a: tuple[int, int], b: tuple[int, int]) -> float:
        return sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)
    
    def get_tile(self, tile_grid_pos: tuple[int, int]) -> Tile:
        return self.tiles[tile_grid_pos[0]][tile_grid_pos[1]]

    def valid_pos (self, pos: tuple[int, int]) -> bool:
        valid_x = pos[0] >= 0 and pos[0] <= self.w
        valid_y = pos[1] >= 0 and pos[1] <= self.h
        return valid_x and valid_y
    
    def valid_rect (self, rect: Rect) -> bool:
        return self.valid_pos(rect.topleft) and self.valid_pos(rect.bottomright)


    # Location finding
    def to_tile(self, pos: tuple[int, int]) -> tuple[Tile]:
        x, y = pos
        g_x = x // TILE_PIXEL_SIZE[0]
        g_y = y // TILE_PIXEL_SIZE[1]
        return self.tiles[g_x][g_y]

    # Drawing
    def draw_screen(self, screen: Surface, scroll_offset: tuple[int, int]):
        draw_pos = (-scroll_offset[0], -scroll_offset[1])
        draw_rect = Rect(draw_pos, self.size)
        draw.rect(screen, (0, 0, 0), draw_rect)
        screen.blit(self.buffer, draw_pos)