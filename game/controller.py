import os
import shutil

import pygame as pg
import subprocess
from time import sleep, time

from ..character import Character, CharacterTracker
from ..datapacks import NPCData, WorldData
from ..world import World


FPS = 24
TPF = 1.0 / FPS

CWD = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
FFMPEG = os.path.join(CWD, 'ffmpeg', 'bin', 'ffmpeg')
TMP = os.path.join(CWD, 'tmp')
OUTPUT = os.path.join(CWD, 'output.mp4')


class Controller:
    def __init__(
                self, 
                screen: pg.Surface, 
                world: WorldData,
                debug: bool = False
            ):
        self.screen = screen
        self.world = World(world)
        self.buffer = pg.Surface((world.w * 32, world.h * 32))

        self.running = True

        # NPC/interaction data
        self.characters = CharacterTracker(self.world)

        # Debug/extra frame metrics
        self.debug = debug
        self.frames_per_print = 300
        self.curr_frame = 0
        self.frame_total = 0

        for npc in world.npc_data:
            self.add_npc(npc)

        if os.path.exists(TMP): shutil.rmtree(TMP)
        if os.path.exists(OUTPUT): os.remove(OUTPUT)
        os.mkdir(TMP)


    # Utility
    def add_npc(self, npc_data: NPCData):
        character_type = npc_data.character_type
        start_pos = npc_data.start_tile[0] * 32, npc_data.start_tile[1] * 32
        npc = Character(character_type, start_pos, npc_data.hostile)
        self.characters.add_char(npc)

    def add_npcs(self, npcs_data: list[NPCData]):
        for npc_data in npcs_data:
            self.add_npc(npc_data)


    # Drawing and rendering
    def draw_characters(self):
        chars = sorted(self.characters.all, key=lambda c: c.pos[1])
        for char in chars:
            self.buffer.blit(char.curr_img, char.draw_pos)

    def render(self, i: int):
        self.world.draw_screen(self.buffer, (0, 0))
        self.draw_characters()
        self.screen.blit(
            self.buffer,
            (0, 0)
        )
        pg.display.update()
        pg.image.save(self.buffer, os.path.join(TMP, f'{str(i).rjust(8, '0')}.png'))


    # NPC actions
    def npc_actions(self):
        self.characters.char_actions()


    # Updating characters
    def update_characters(self, sprinting:bool=False):
        for char in self.characters.all:
            char.update()


    # Running the game and metrics
    def fps_data(self, last_frame:float):
        self.frame_total += last_frame
        self.curr_frame += 1
        if self.curr_frame % self.frames_per_print == 0:
            tpf = self.frame_total / self.curr_frame
            print(f"Frame {self.curr_frame}: avg. time per frame - {tpf} sec., avg. fps - {1.0 / tpf}, last frame - {last_frame} sec.")

    def update(self, i: int):
        sprinting = self.handle_events()
        self.npc_actions()
        self.update_characters(sprinting)
        self.render(i)
        if len(self.characters.bad) == 0 or len(self.characters.good) == 0:
            self.running = False

    def run(self):
        self.world.draw_screen(self.buffer, (0, 0))
        i = 0
        while self.running:
            f_start = time()
            self.update(i)
            f_time = time() - f_start
            self.fps_data(f_time)
            diff = TPF - (time() - f_start)
            if diff > 0:
                sleep(diff)
            i += 1
        pg.quit()
        subprocess.run(
            [FFMPEG, '-framerate', '24', '-i', f'{TMP}/%08d.png', OUTPUT]
        )


    # Main event handling
    def handle_events(self) -> bool:
        # Single press events available during interaction
        events = pg.event.get()
        for event in events:
            if event.type == pg.QUIT:
                self.running = False
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    self.running = False
        return False