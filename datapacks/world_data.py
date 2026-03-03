from __future__ import annotations

from .npc_data import NPCData
from .tile_data import TileData

class WorldData:
    def __init__(
                self, 
                name: str,
                npc_data: list[NPCData],
                tile_data: list[list[TileData]] 
            ):
        self.name = name
        self.npc_data = npc_data
        self.tile_data = tile_data
        self.w, self.h = len(tile_data), len(tile_data[0])