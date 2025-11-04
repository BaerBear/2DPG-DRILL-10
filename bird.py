from pico2d import load_image
import random

import game_framework

TIME_PER_ACTION = 0.2
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 14

PIXEL_PER_METER = (10.0 / 0.3)
RUN_SPEED_KMPH = 70.0
RUN_SPEED_MPM = (RUN_SPEED_KMPH * 1000.0 / 60.0)
RUN_SPEED_MPS = (RUN_SPEED_MPM / 60.0)
RUN_SPEED_PPS = (RUN_SPEED_MPS * PIXEL_PER_METER)

class Bird:
    image = None
    def __init__(self):
        if not Bird.image:
            Bird.image = load_image("bird_animation.png")
        self.x, self.y = random.randint(100, 1500), random.randint(300, 500)
        self.frame = random.randint(0, FRAMES_PER_ACTION)
        self.frame_y_offset = 2
        self.frame_x_offset = 5
        self.face_dir = random.randint(0, 1)
        if self.face_dir == 0: self.face_dir = -1

    def update(self):
        self.frame = (self.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % 14
        if int(self.frame) % 5 == 0:
            if self.frame_y_offset == 0:
                self.frame_y_offset = 2
            else: self.frame_y_offset -= 1
        if self.frame_y_offset == 0:
            self.frame_x_offset = 4
        else:
            self.frame_x_offset = 5

        self.x += self.face_dir * RUN_SPEED_PPS * game_framework.frame_time

        if (self.x < 50 and self.face_dir == -1) or (self.x > 1550 and self.face_dir == 1):
            self.face_dir *= -1

    def draw(self):
        if self.face_dir == 1:
            self.image.clip_draw(int(self.frame) % self.frame_x_offset * 183, self.frame_y_offset * 169, 183, 169, self.x, self.y, 90, 90)
        elif self.face_dir == -1:
            self.image.clip_composite_draw(int(self.frame) % self.frame_x_offset * 183, self.frame_y_offset * 169, 183, 169, 0, 'h', self.x, self.y, 90, 90)