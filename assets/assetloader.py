from typing import Dict, List, Tuple

from os.path import dirname, realpath
from pygame import image, Rect, Surface, SRCALPHA

from .tileassets import TileAssetEnum

from ..common import Action, Direction, cardinal_directions
from ..datapacks.tile_data import TileData

ASSET_SHEET_PATH = dirname(realpath(__file__)) + "//tile_assets//interior.png"
TILE_PIXEL_SIZE = (32, 32)

CHAR_SHEET_PATH = dirname(realpath(__file__)) + "//character_assets//"

DEATH_ROW = 20
DEATH_IMAGES = 6
DEATH_IMG_SIZE = (64, 64)
DEATH_Y = 1280

ALPHA = 63
GREEN = (0, 255, 0)
RED = (255, 0, 0)

asset_sheet = None

def init_assets():
    global asset_sheet
    asset_sheet = image.load(ASSET_SHEET_PATH)
    asset_sheet.set_colorkey((5, 5, 5))

def load_tile_asset(asset_type:TileAssetEnum) -> Surface:
    asset = Surface(TILE_PIXEL_SIZE, SRCALPHA)
    asset.blit(asset_sheet, (0, 0), asset_type.rect)
    return asset

def create_tile_image(tile_data:TileData, view_passable:bool=False) -> Surface:
    tile_image = load_tile_asset(tile_data.background)
    tile_image.blit(load_tile_asset(tile_data.overlay), (0, 0))
    if view_passable:
        passable_overlay = Surface(TILE_PIXEL_SIZE)
        passable_overlay.set_alpha(ALPHA)
        color = GREEN if tile_data.passable else RED
        passable_overlay.fill(color)
        tile_image.blit(passable_overlay, (0, 0))
    return tile_image

def to_character_filepath(character_name:str) -> str:
    filepath = CHAR_SHEET_PATH + character_name
    return filepath

def load_character_images(character_name:str) -> Tuple[Dict[Action, Dict[Direction, List[Surface]]], List[Surface]]:
    filepath = to_character_filepath(character_name)
    char_sheet = image.load(filepath)
    action_images = { action: {direction: [] for direction in cardinal_directions()} for action in Action }

    for action in Action:
        w = action.img_w
        h = action.img_h
        for direction in cardinal_directions():
            row_y = action.asset_y + direction.asset_row_offset * h
            for i in range(action.n_images):
                col_x = i * w
                img = Surface((w, h), SRCALPHA)
                img_pos = (col_x, row_y)
                img_rect = Rect(img_pos, (w, h))
                img.blit(char_sheet, (0, 0), img_rect)
                action_images[action][direction].append(img)

    death_images = []
    for i in range(DEATH_IMAGES):
        death_col_x = i * DEATH_IMG_SIZE[0]
        img = Surface(DEATH_IMG_SIZE, SRCALPHA)
        img_pos = (death_col_x, DEATH_Y)
        img_rect = Rect(img_pos, DEATH_IMG_SIZE)
        img.blit(char_sheet, (0, 0), img_rect)
        death_images.append(img)

    return action_images, death_images

def load_preview(character_name:str) -> Surface:
    filepath = to_character_filepath(character_name)
    char_sheet = image.load(filepath)
    img = Surface(DEATH_IMG_SIZE, SRCALPHA)
    img_pos = (0, DEATH_Y)
    img_rect = Rect(img_pos, DEATH_IMG_SIZE)
    img.blit(char_sheet, (0, 0), img_rect)
    return img