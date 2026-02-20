import pygame
import math
from pygame import Vector2
from Food import Food
from NeuralNet import NeuralNet

SIZE = 20
HIDDEN_LAYERS = 2
HIDDEN_NODES = 16


class Snake:

    def __init__(self, layers=HIDDEN_LAYERS, foods=None,
                 human_playing=False, model_loaded=False,
                 screen_width=1200, screen_height=800):

        self.score = 0
        self.life_left = 200
        self.lifetime = 0
        self.x_vel = SIZE
        self.y_vel = 0
        self.food_iterate = 0

        self.fitness = 0.0
        self.dead = False
        self.replay = False

        self.vision = [0.0] * 24
        self.decision = [0.0] * 4

        self.screen_width = screen_width
        self.screen_height = screen_height

        self.head = Vector2(800, screen_height // 2)
        self.body = []

        # Food setup
        if foods:
            self.replay = True
            self.food_list = [f.copy() for f in foods]
            self.food = self.food_list[self.food_iterate]
            self.food_iterate += 1
        else:
            self.food = Food()
            self.food_list = [self.food.copy()]

        # Initial body
        self.body.append(Vector2(800, (screen_height // 2) + SIZE))
        self.body.append(Vector2(800, (screen_height // 2) + 2 * SIZE))

        # Neural network placeholder
        self.brain = NeuralNet(24, HIDDEN_NODES, 4, layers) if not human_playing else None

    # ---------------------------------------
    # GENETIC ALGORITHM METHODS
    # ---------------------------------------

    def clone(self):
        """Create a clone for the new generation"""
        clone = Snake(HIDDEN_LAYERS)
        clone.brain = self.brain.clone()
        return clone

    def clone_for_replay(self):
        """Create a clone with the same food sequence for replay"""
        clone = Snake(HIDDEN_LAYERS, self.food_list)
        clone.brain = self.brain.clone()
        return clone

    def crossover(self, parent):
        """Genetic crossover between two snakes"""
        child = Snake(HIDDEN_LAYERS)
        child.brain = self.brain.crossover(parent.brain)
        return child

    def mutate(self):
        """Mutate the snake's brain"""
        self.brain.mutate(0.05)

    # ---------------------------------------
    # COLLISION METHODS
    # ---------------------------------------

    def body_collide(self, x, y):
        return any(segment.x == x and segment.y == y for segment in self.body)

    def food_collide(self, x, y):
        return x == self.food.pos.x and y == self.food.pos.y

    def wall_collide(self, x, y):
        return (
                x >= self.screen_width - SIZE or
                x < 400 + SIZE or
                y >= 620 or  # Bottom: 20 (top) + 600 (height) = 620
                y < SIZE
        )

    # ---------------------------------------
    # DRAW
    # ---------------------------------------

    def show(self, screen):
        self.food.show(screen)

        # Draw body
        for segment in self.body:
            pygame.draw.rect(screen, (255, 255, 255),
                             (segment.x, segment.y, SIZE, SIZE))

        # Draw head
        color = (150, 150, 150) if self.dead else (255, 255, 255)
        pygame.draw.rect(screen, color,
                         (self.head.x, self.head.y, SIZE, SIZE))

    # ---------------------------------------
    # MOVEMENT
    # ---------------------------------------

    def move(self, human_playing=False, model_loaded=False):
        if self.dead:
            return

        if not human_playing and not model_loaded:
            self.lifetime += 1
            self.life_left -= 1

        if self.food_collide(self.head.x, self.head.y):
            self.eat(human_playing, model_loaded)

        self.shift_body()

        if self.wall_collide(self.head.x, self.head.y):
            self.dead = True
        elif self.body_collide(self.head.x, self.head.y):
            self.dead = True
        elif self.life_left <= 0 and not human_playing:
            self.dead = True

    def shift_body(self):
        prev = self.head.copy()
        self.head.x += self.x_vel
        self.head.y += self.y_vel

        for i in range(len(self.body)):
            temp = self.body[i].copy()
            self.body[i] = prev
            prev = temp

    # ---------------------------------------
    # EATING
    # ---------------------------------------

    def eat(self, human_playing, model_loaded):
        self.score += 1

        # Reset starvation counter
        if not human_playing and not model_loaded:
            self.life_left = 500

        # Grow snake
        last = self.body[-1] if self.body else self.head
        self.body.append(Vector2(last.x, last.y))

        # Generate new food
        if not self.replay:
            self.food = Food()

            # Ensure food doesn't spawn inside body
            while self.body_collide(self.food.pos.x, self.food.pos.y):
                self.food = Food()

            if not human_playing:
                self.food_list.append(self.food.copy())
        else:
            self.food = self.food_list[self.food_iterate]
            self.food_iterate += 1

    # ---------------------------------------
    # FITNESS
    # ---------------------------------------

    def calculate_fitness(self):
        if self.score < 10:
            self.fitness = math.floor(self.lifetime ** 2) * (2 ** self.score)
        else:
            self.fitness = math.floor(self.lifetime ** 2)
            self.fitness *= (2 ** 10)
            self.fitness *= (self.score - 9)

    # ---------------------------------------
    # AI VISION
    # ---------------------------------------

    def look(self):
        directions = [
            Vector2(-SIZE, 0), Vector2(-SIZE, -SIZE),
            Vector2(0, -SIZE), Vector2(SIZE, -SIZE),
            Vector2(SIZE, 0), Vector2(SIZE, SIZE),
            Vector2(0, SIZE), Vector2(-SIZE, SIZE)
        ]

        self.vision = []
        for d in directions:
            self.vision.extend(self.look_in_direction(d))

    def look_in_direction(self, direction):
        look = [0.0, 0.0, 0.0]
        pos = self.head.copy()
        distance = 0
        food_found = False
        body_found = False

        pos += direction
        distance += 1

        while not self.wall_collide(pos.x, pos.y):

            if not food_found and self.food_collide(pos.x, pos.y):
                food_found = True
                look[0] = 1.0

            if not body_found and self.body_collide(pos.x, pos.y):
                body_found = True
                look[1] = 1.0

            pos += direction
            distance += 1

        look[2] = 1.0 / distance
        return look

    # ---------------------------------------
    # THINK
    # ---------------------------------------

    def think(self):
        if not self.brain:
            return

        self.decision = self.brain.output(self.vision)
        max_index = self.decision.index(max(self.decision))

        if max_index == 0:
            self.move_up()
        elif max_index == 1:
            self.move_down()
        elif max_index == 2:
            self.move_left()
        elif max_index == 3:
            self.move_right()

    # ---------------------------------------
    # DIRECTION CONTROL
    # ---------------------------------------

    def move_up(self):
        if self.y_vel != SIZE:
            self.x_vel, self.y_vel = 0, -SIZE

    def move_down(self):
        if self.y_vel != -SIZE:
            self.x_vel, self.y_vel = 0, SIZE

    def move_left(self):
        if self.x_vel != SIZE:
            self.x_vel, self.y_vel = -SIZE, 0

    def move_right(self):
        if self.x_vel != -SIZE:
            self.x_vel, self.y_vel = SIZE, 0

