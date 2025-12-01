from pico2d import load_image, load_font, draw_rectangle, get_canvas_width, get_canvas_height, clamp
from sdl2 import SDL_KEYDOWN, SDLK_SPACE, SDLK_RIGHT, SDL_KEYUP, SDLK_LEFT, SDLK_UP, SDLK_DOWN

import common
import game_world
import game_framework

from state_machine import StateMachine

class Ball:
    def __init__(self, x, y):

        self.x = x
        self.y = y
        self.image = load_image('ball21x21.png')


    def update(self):
        pass

    def handle_event(self, event):
        pass


    def draw(self):
        self.image.draw(self.x - common.court.window_left, self.y - common.court.window_bottom)

    # fill here
    def get_bb(self):
        return self.x - 20, self.y - 20, self.x + 20, self.y + 20

    def handle_collision(self, group, other):
        if group == 'player:ball':
            game_world.remove_object(self)