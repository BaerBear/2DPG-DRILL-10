from pico2d import load_image
import random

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