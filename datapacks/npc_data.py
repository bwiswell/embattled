from __future__ import annotations

from ..common import CharacterType

class NPCData:
    def __init__(
                self, 
                character_type: CharacterType,
                start_tile: tuple[int, int],
                hostile: bool
            ):
        self.character_type = character_type
        self.start_tile = start_tile
        self.hostile = hostile