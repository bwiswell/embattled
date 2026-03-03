from enum import Enum

from ..common import Action

class CharacterType(Enum):
    def __new__(cls, *args, **kwds):
        value = len(cls.__members__)
        obj = object.__new__(cls)
        obj._value_ = value
        return obj

    def __init__(
                self, 
                max_hp: int, 
                regen: float, 
                walk: int, 
                sprint: int, 
                attack_type: Action, 
                attack_range: int, 
                attack_damage: int, 
                cooldown: float, 
                filepath: str
            ):
        self.max_hp = max_hp
        # Per five seconds
        self.regen = regen / (24 * 5)
        self.walk = walk
        self.sprint = sprint
        self.attack_type = attack_type
        self.attack_range = attack_range
        self.attack_damage = attack_damage
        self.cooldown = int(cooldown * 24)
        self.filepath = filepath

    SKELETON_ARCHER = 50, 1, 4, 6, Action.RANGED, 200, 6, 1, 'skeleton_archer.png'
    SPEARMAN = 150, 1, 2, 4, Action.SHORT_SPEAR, 50, 12, 1.8, 'spearman.png'
    ORC = 100, 1, 3, 5, Action.SHORT_SWORD, 50, 6, 0.95, 'orc.png'
    SWORDSMAN = 125, 1, 3, 5, Action.LONG_SWORD, 70, 10, 1.5, 'swordsman.png'