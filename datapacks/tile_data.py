from ..assets.tileassets import Backgrounds, Overlays


class TileData:
    def __init__(
                self, 
                background: Backgrounds = Backgrounds.DEFAULT,
                overlay: Overlays = Overlays.NONE,
                passable: bool = True
            ):
        self.background = Backgrounds.DEFAULT
        self.overlay = Overlays.NONE
        self.passable = True

    def set_background(self, background:Backgrounds):
        self.background = background

    def set_overlay(self, overlay:Overlays):
        self.overlay = overlay