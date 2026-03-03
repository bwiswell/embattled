from typing import List, Tuple

from enum import Enum
from math import atan2, degrees

class Direction(Enum):
    def __new__(cls, *args, **kwds):
        value = len(cls.__members__)
        obj = object.__new__(cls)
        obj._value_ = value
        return obj

    def __init__(self, dx:int, dy:int, cardinal:bool, asset_row_offset:int=-20):
        self.dx = dx
        self.dy = dy
        self.cardinal = cardinal
        self.asset_row_offset = asset_row_offset

    N = 0, -1, True, 0
    NE = 1, -1, False
    E = 1, 0, True, 3
    SE = 1, 1, False
    S = 0, 1, True, 2
    SW = -1, 1, False
    W = -1, 0, True, 1
    NW = -1, -1, False

def cardinal_directions() -> List[Direction]:
    return [direction for direction in Direction if direction.cardinal]

def to_direction(x:int, y:int) -> Direction:
    if x < 0:
        if y < 0:
            return Direction.NW
        elif y == 0:
            return Direction.W
        else:
            return Direction.SW
    elif x == 0:
        if y < 0:
            return Direction.N
        else:
            return Direction.S
    else:
        if y < 0:
            return Direction.NE
        elif y == 0:
            return Direction.E
        else:
            return Direction.SE

def to_cardinal_direction(x:int, y:int) -> Direction:
    angle = degrees(atan2(y, x))
    angle %= 360
    if 315 <= angle or angle < 45:
        return Direction.E
    elif 45 <= angle and angle < 135:
        return Direction.S
    elif 135 <= angle and angle < 225:
        return Direction.W
    elif 225 <= angle and angle < 315:
        return Direction.N