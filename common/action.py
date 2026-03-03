from enum import Enum

class Action(Enum):
    def __new__(cls, *args, **kwds):
        value = len(cls.__members__)
        obj = object.__new__(cls)
        obj._value_ = value
        return obj

    def __init__(self, asset_y:int, n_images:int, img_w:int, img_h:int):
        self.asset_y = asset_y
        self.n_images = n_images
        self.img_w = img_w
        self.img_h = img_h

    LONG_SPEAR = 1344, 8, 192, 192
    LONG_SWORD = 1344, 6, 192, 192
    MOVE = 512, 9, 64, 64
    SHORT_SPEAR = 256, 8, 64, 64
    SHORT_SWORD = 768, 6, 64, 64
    STOP = 512, 1, 64, 64
    RANGED = 1024, 13, 64, 64