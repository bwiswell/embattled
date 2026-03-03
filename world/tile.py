from __future__ import annotations

from pygame import Rect, Surface

from ..assets.assetloader import create_tile_image
from ..datapacks.tile_data import TileData

TILE_PIXEL_SIZE = (32, 32)

class Tile:
    def __init__(
                self, 
                pos: tuple[int, int], 
                tile_data:TileData
            ):
        #Positioning
        self.gx, self.gy = self.gpos = pos
        self.x = self.gx * TILE_PIXEL_SIZE[0]
        self.y = self.gy * TILE_PIXEL_SIZE[1]
        self.pos = self.x, self.y
        self.rect = Rect(self.pos, TILE_PIXEL_SIZE)

        # Surfaces
        self.tile_image = create_tile_image(tile_data)

        # Tile properties
        self.passable = tile_data.passable


    # Utility
    def set_neighbors (self, neighbors: list[Tile]):
        self.neighbors = neighbors

    def center (self) -> tuple[int, int]:
        return self.rect.center


    # Drawing
    def draw_sector(self, sector_image: Surface):
        sector_image.blit(self.tile_image, self.pos)