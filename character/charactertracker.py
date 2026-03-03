from typing import Callable

from math import inf

from .character import Character

from ..world.world import World

class CharacterTracker:
    def __init__(self, world: World):
        self.all: list[Character] = []
        self.bad: list[Character] = []
        self.good: list[Character] = []

        self.world = world


    # Utility
    def add_char(self, char: Character):
        self.all.append(char)
        faction_dict = self.bad if char.hostile else self.good
        faction_dict.append(char)

    def remove(self, char:Character):
        self.all.remove(char)
        faction_dict = self.bad if char.hostile else self.good
        faction_dict.remove(char)

    # Updating Characters
    def test_and_remove(self, char:Character):
        if char.dead:
            self.remove(char)

    def char_actions(self):
        for char in self.all:
            self.test_and_remove(char)
        for char in self.all:
            char.act(self.world, self.closest_valid_target(char))

    
    # Finding characters
    def closest_char(
                self, 
                from_pos: tuple[int, int], 
                max_distance: float = inf, 
                char_filter:Callable = None
            ) -> Character:
        chars = []
        for char in self.all:
            dist = self.world.distance(from_pos, char.center())
            if dist <= max_distance:
                chars.append((char, dist))
        if len(chars) > 0:
            if char_filter is not None:
                chars = [(char, dist) for (char, dist) in chars if char_filter(char)]
            if len(chars) > 0:
                chars.sort(key=lambda c: c[1])
                return chars[0][0]
        return None

    def closest_valid_target(self, char:Character) -> Character:
        from_pos = char.center()
        char_filter = lambda c: (c.hostile != char.hostile) and not c.dying
        return self.closest_char(from_pos=from_pos, char_filter=char_filter)        