import random
from Snake import Snake

replay_best = True
evolution = []


class Population:

    def __init__(self, size):
        self.snakes = [Snake() for _ in range(size)]
        self.best_snake = self.snakes[0].clone()
        self.best_snake.replay = True

        self.best_snake_score = 0
        self.gen = 0
        self.samebest = 0

        self.best_fitness = 0.0
        self.fitness_sum = 0.0

    # ---------------------------------------
    # CHECK IF GENERATION IS DONE
    # ---------------------------------------

    def done(self):
        for snake in self.snakes:
            if not snake.dead:
                return False

        if not self.best_snake.dead:
            return False

        return True

    # ---------------------------------------
    # UPDATE ALL SNAKES
    # ---------------------------------------

    def update(self):
        if not self.best_snake.dead:
            self.best_snake.look()
            self.best_snake.think()
            self.best_snake.move()

        for snake in self.snakes:
            if not snake.dead:
                snake.look()
                snake.think()
                snake.move()

    # ---------------------------------------
    # DRAW
    # ---------------------------------------

    def show(self, screen):
        if replay_best:
            # Show the best snake playing
            self.best_snake.show(screen)
            
            # Show its brain (only once!)
            if self.best_snake.brain:
                self.best_snake.brain.show(
                    screen,
                    20,  # x
                    50,  # y
                    360,  # width
                    660,  # height
                    self.best_snake.vision,
                    self.best_snake.decision
                )
        else:
            # Show all living snakes (no brain visualization)
            for snake in self.snakes:
                if not snake.dead:
                    snake.show(screen)

    # ---------------------------------------
    # FIND BEST SNAKE
    # ---------------------------------------

    def set_best_snake(self):
        max_fitness = 0
        max_index = 0

        for i, snake in enumerate(self.snakes):
            if snake.fitness > max_fitness:
                max_fitness = snake.fitness
                max_index = i

        if max_fitness > self.best_fitness:
            self.best_fitness = max_fitness
            self.best_snake = self.snakes[max_index].clone_for_replay()
            self.best_snake_score = self.snakes[max_index].score
        else:
            self.best_snake = self.best_snake.clone_for_replay()

    # ---------------------------------------
    # PARENT SELECTION (ROULETTE WHEEL)
    # ---------------------------------------

    def select_parent(self):
        rand = random.uniform(0, self.fitness_sum)
        summation = 0

        for snake in self.snakes:
            summation += snake.fitness
            if summation > rand:
                return snake

        return self.snakes[0]

    # ---------------------------------------
    # NATURAL SELECTION
    # ---------------------------------------

    def natural_selection(self):
        new_snakes = []

        self.set_best_snake()
        self.calculate_fitness_sum()

        # Keep best snake
        new_snakes.append(self.best_snake.clone())

        # Create rest by crossover + mutation
        for _ in range(1, len(self.snakes)):
            parent1 = self.select_parent()
            parent2 = self.select_parent()

            child = parent1.crossover(parent2)
            child.mutate()

            new_snakes.append(child)

        self.snakes = new_snakes
        evolution.append(self.best_snake_score)
        self.gen += 1

    # ---------------------------------------
    # FITNESS
    # ---------------------------------------

    def calculate_fitness(self):
        for snake in self.snakes:
            snake.calculate_fitness()

    def calculate_fitness_sum(self):
        self.fitness_sum = sum(snake.fitness for snake in self.snakes)

    # ---------------------------------------
    # OPTIONAL MUTATION (NOT USED)
    # ---------------------------------------

    def mutate(self):
        for snake in self.snakes[1:]:
            snake.mutate()
