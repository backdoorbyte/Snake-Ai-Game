import pygame
import random
from pygame import Vector2

SIZE = 20


class Food:
    def __init__(self):
        # Equivalent to:
        # int x = 400 + SIZE + floor(random(38))*SIZE;
        # int y = SIZE + floor(random(38))*SIZE;

        x = 400 + SIZE + random.randrange(38) * SIZE
        y = SIZE + random.randrange(30) * SIZE

        self.pos = Vector2(x, y)

    def show(self, screen):
        pygame.draw.rect(
            screen,
            (255, 0, 0),  # red
            (self.pos.x, self.pos.y, SIZE, SIZE)
        )

    def copy(self):
        clone = Food()
        clone.pos = Vector2(self.pos.x, self.pos.y)
        return clone
