from pico2d import load_image
import random

TIME_PER_ACTION = 0.2
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 15

class Bird:
    image = None
    def __init__(self):
        if not Bird.image:
            Bird.image = load_image("bird_animation.png")
        self.x, self.y = random.randint(100, 700), random.randint(300, 500)
        self.frame = 0
        self.face_dir = random.randint(-1, 1)

    def update(self):
        self.frame += 1

    def draw(self):
        if self.face_dir == 1:
            self.image.clip_draw(int(self.frame) * 183.6, 101.2, 183.6, 101.2, self.x, self.y)
        else:
            self.image.clip_draw(int(self.frame) * 183.6, 101.2, 183.6, 101.2, 0, 'v', self.x, self.y)