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
        self.face_dir = 1

    def update(self):
        pass

    def draw(self):
        pass