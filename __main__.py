from random import randint
import subprocess

import pygame as pg

from .assets import init_assets
from .assets.mapio import load, save
from .common import CharacterType
from .datapacks import NPCData, TileData, WorldData
from .game.controller import Controller


pg.init()
init_assets()

def rand_pos (w: int, h: int) -> tuple[int, int]:
    return randint(0, w - 1), h

def create_npcs (w: int, h: int) -> list[NPCData]:
    npcs: list[NPCData] = []
    for j in range(2):
        for i in range(5, h - 5, 3):
            npcs.append(
                NPCData(
                    CharacterType.SPEARMAN,
                    (w // 2 + 2 + 5 * j, i),
                    False
                )
            )
    for i in range(5, h - 5, 3):
        for j in range(1):
            npcs.append(
                NPCData(
                    CharacterType.SWORDSMAN,
                    (w // 2 + 12 + 5 * j, i),
                    False
                )
            )
    for j in range(2):
        for i in range(5, h - 5, 2):
            npcs.append(
                NPCData(
                    CharacterType.ORC,
                    (w // 2 - 2 - 5 * j, i),
                    True
                )
            )
    for i in range(5, h - 5, 4):
        for j in range(1):
            npcs.append(
                NPCData(
                    CharacterType.SKELETON_ARCHER,
                    (w // 2 - 12 - 5 * j, i),
                    True
                )
            )
    return npcs

def create_tile_data (w: int, h: int) -> list[list[TileData]]:
    tiles: list[list[TileData]] = []
    for x in range(w):
        col: list[TileData] = []
        for y in range(h):
            col.append(TileData(passable=randint(0, 1) != 2))
        tiles.append(col)
    return tiles


w, h = 48, 27
sw, sh = w * 32, h * 32
n = 10

save(
    WorldData(
        'test-a',
        create_npcs(w, h),
        create_tile_data(w, h)
    )
)

screen = pg.display.set_mode((sw, sh))
world = load('test-a')
controller = Controller(screen, world)
controller.run()