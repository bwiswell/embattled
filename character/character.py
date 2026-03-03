from __future__ import annotations

from random import randint

from pygame import draw, Rect, Surface, SRCALPHA

from ..assets import load_character_images
from ..common import Action, CharacterType, Direction, cardinal_directions, to_cardinal_direction
from ..world import World

BLACK = (0, 0, 0)
CHAR_HP_SIZE = (64, 6)
CHAR_PIXEL_SIZE = (64, 64)
INTERACTION_DISTANCE = 48
BLUE = (0, 0, 255)
RED = (255, 0, 0)

class Character:

    def __init__(
                self, 
                character_type: CharacterType, 
                start_pos: tuple[int, int], 
                hostile: bool
            ):
        # Positioning
        self.pos = start_pos
        self.draw_pos = start_pos

        # Role attributes
        self.hostile = hostile

        # Stats
        self.max_hp = character_type.max_hp
        self.hp = character_type.max_hp
        self.walk = character_type.walk
        self.sprint = character_type.sprint
        self.regen = character_type.regen
        self.attack_type = character_type.attack_type
        self.attack_range = character_type.attack_range
        self.attack_damage = character_type.attack_damage
        self.cooldown = character_type.cooldown

        # Images
        self.action_images, self.death_images = load_character_images(character_type.filepath)
        self.curr_action = Action.MOVE
        self.curr_direction = Direction.S
        self.curr_index = 0
        self.curr_img = None
        next_img = self.action_images[self.curr_action][self.curr_direction][self.curr_index]
        self.set_next_image(next_img)

        # Action availability
        self.can_act = True
        self.can_move = True
        self.cooldown_counter = 0
        self.dead = False
        self.dying = False


    ### UTILITY ###
    def rect (self) -> Rect:
        return Rect(self.pos, CHAR_PIXEL_SIZE)

    def redraw_rect (self) -> Rect:
        return Rect(self.draw_pos, self.curr_img.get_size())

    def center (self) -> tuple[int, int]:
        return self.rect().center

    def project (self, x:int=0, y:int=0, sprinting:bool=False) -> Rect:
        new_x = self.pos[0] + x * (self.sprint if sprinting else self.walk)
        new_y = self.pos[1] + y * (self.sprint if sprinting else self.walk)
        return Rect((new_x, new_y), CHAR_PIXEL_SIZE)

    def set_turn_action (self, action: Action, direction: Direction=None):
        direction = self.curr_direction if direction is None else direction
        if self.curr_action != action or self.curr_direction != direction:
            self.curr_action = action
            self.curr_direction = direction
            self.curr_index = 0

    def set_next_image (self, next_img: Surface):
        x_offset = CHAR_PIXEL_SIZE[0] // 2 - next_img.get_width() // 2
        y_offset = CHAR_PIXEL_SIZE[1] // 2 - next_img.get_height() // 2
        draw_x = self.pos[0] + x_offset
        draw_y = self.pos[1] + y_offset
        self.draw_pos = (draw_x, draw_y)
        image = Surface(next_img.get_size(), SRCALPHA)
        image.blit(next_img, (0, 0))
        hp_bar_length = int((CHAR_HP_SIZE[0] - 2) * (self.hp / self.max_hp))
        hp_x = next_img.get_width() // 2 - 32
        hp_y = next_img.get_height() // 2 - 32
        hp_bar = Rect((hp_x + 1, hp_y + 1), (hp_bar_length, CHAR_HP_SIZE[1] - 2))
        hp_outline = Rect((hp_x, hp_y), CHAR_HP_SIZE)
        draw.rect(image, RED if self.hostile else BLUE, hp_bar)
        draw.rect(image, BLACK, hp_outline, 1)
        self.curr_img = image

    def target_direction (self, target: Character) -> Direction:
        my_c = self.center()
        targ_c = target.center()
        x_vector = targ_c[0] - my_c[0]
        y_vector = targ_c[1] - my_c[1]
        direction = to_cardinal_direction(x_vector, y_vector)
        return direction


    # Actions
    def move (self, direction:Direction, pos:tuple[int, int]):
        self.set_turn_action(Action.MOVE, direction)
        self.pos = pos

    def stop_moving (self):
        self.set_turn_action(Action.STOP)

    def die (self):
        self.can_act = False
        self.can_move = False
        self.dying = True
        self.curr_index = 0

    def take_damage (self, damage:int):
        self.hp -= damage
        if self.hp <= 0:
            self.die()

    def regenerate (self):
        self.hp = min(self.max_hp, self.hp + self.regen)

    def attack (self, target: Character):
        direction = self.curr_direction
        if target is not None:
            target.take_damage(self.attack_damage)
            direction = self.target_direction(target)
            self.can_act = False
            self.can_move = False
            self.set_turn_action(self.attack_type, direction)
        else:
            self.stop_moving()


    # Update and draw
    def update_action(self, sprinting:bool=False):
        if self.cooldown_counter > 0:
            self.cooldown_counter -= 1
            if self.cooldown_counter == 0:
                self.can_act = True
        next_img = self.action_images[self.curr_action][self.curr_direction][self.curr_index]
        self.set_next_image(next_img)
        self.curr_index += 1 + (self.curr_action == Action.MOVE and sprinting)
        if self.curr_index >= len(self.action_images[self.curr_action][self.curr_direction]):
            if not self.can_move:
                self.can_move = True
                self.cooldown_counter = self.cooldown
            self.curr_index = 0

    def update_death(self):
        next_img = self.death_images[self.curr_index]
        self.set_next_image(next_img)
        self.curr_index += 1
        if self.curr_index == len(self.death_images):
            self.dead = True

    def update(self, sprinting:bool=False):
        if not self.dead:
            if not self.dying:
                self.update_action(sprinting)
                self.regenerate()
            else:
                self.update_death()

    def fleeing (self) -> bool:
        return False # self.hp <= self.max_hp / 10

    def in_range (self, world: World, target: Character) -> bool:
        return world.distance(self.center(), target.center()) <= self.attack_range

    def get_choice (self, choices: list[object]) -> object:
        if len(choices) == 1 or randint(0, 7) > 0:
            return choices[0]
        else:
            return self.get_choice(choices[1:])

    def move_npc_towards_target(self, world: World, target: Character):
        candidates = []
        for direction in cardinal_directions():
            proposed = self.project(direction.dx, direction.dy)
            if world.valid_rect(proposed):
                candidates.append((direction, proposed))
        if len(candidates) > 0:
            candidates.sort(key=lambda c: world.distance(c[1].center, target.center()), reverse=self.fleeing())
            direction, target = self.get_choice(candidates)
            self.move(direction, target.topleft)
        else:
            self.stop_moving()

    def act(self, world: World, closest_target: Character):
        if closest_target is not None:
            if self.can_act and self.in_range(world, closest_target) and not self.fleeing():
                self.attack(closest_target)
            elif self.can_move and (not self.in_range(world, closest_target) or self.fleeing()):
                self.move_npc_towards_target(world, closest_target)
            elif self.can_move:
                self.stop_moving()
        elif self.can_move:
            self.stop_moving()