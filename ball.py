from pico2d import load_image, load_font, draw_rectangle, get_canvas_width, get_canvas_height, clamp
from sdl2 import SDL_KEYDOWN, SDLK_SPACE, SDLK_RIGHT, SDL_KEYUP, SDLK_LEFT, SDLK_UP, SDLK_DOWN

import common
import game_world
import game_framework

from state_machine import StateMachine

class Ball:
    def __init__(self):

        self.font = load_font('ENCR10B.TTF', 16)

        # self.x, self.y = get_canvas_width() / 2, get_canvas_height() / 2
        self.x = common.court.w // 2
        self.y = common.court.h // 2
        self.image = load_image('ball21x21.png')


    def update(self):
        pass

    def handle_event(self, event):
        pass


    def draw(self):
        pass

    # fill here
    def get_bb(self):
        return self.x - 20, self.y - 50, self.x + 20, self.y + 50

    def handle_collision(self, group, other):
        pass