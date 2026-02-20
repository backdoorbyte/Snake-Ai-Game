import random
import math


class Matrix:
    def __init__(self, r, c, m=None):
        self.rows = r
        self.cols = c
        if m is not None:
            self.matrix = m
        else:
            # Initialize with zeros
            self.matrix = [[0.0 for _ in range(self.cols)] for _ in range(self.rows)]

    def randomize(self):
        """Fill matrix with random values between -1 and 1"""
        for i in range(self.rows):
            for j in range(self.cols):
                self.matrix[i][j] = random.uniform(-1, 1)

    def dot(self, n):
        if self.cols != n.rows:
            raise ValueError(
                f"Dot product dimension mismatch: "
                f"{self.rows}x{self.cols} cannot multiply {n.rows}x{n.cols}"
            )

        result = Matrix(self.rows, n.cols)

        for i in range(self.rows):
            for j in range(n.cols):
                sum_val = 0
                for k in range(self.cols):
                    sum_val += self.matrix[i][k] * n.matrix[k][j]
                result.matrix[i][j] = sum_val

        return result

    def add_bias(self):
        """Adds a bias row with a value of 1 to the matrix"""
        n = Matrix(self.rows + 1, 1)
        for i in range(self.rows):
            n.matrix[i][0] = self.matrix[i][0]
        n.matrix[self.rows][0] = 1.0
        return n

    def activate(self):
        """Applies ReLU activation to the matrix"""
        n = Matrix(self.rows, self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                n.matrix[i][j] = max(0, self.matrix[i][j])
        return n

    def mutate(self, mutation_rate):
        """Slightly adjust weights based on mutation rate"""
        for i in range(self.rows):
            for j in range(self.cols):
                if random.random() < mutation_rate:
                    # randomGaussian replacement using random.gauss
                    self.matrix[i][j] += random.gauss(0, 1) / 5

                    # Keep weights bounded between -1 and 1
                    if self.matrix[i][j] > 1:
                        self.matrix[i][j] = 1
                    if self.matrix[i][j] < -1:
                        self.matrix[i][j] = -1

    def crossover(self, partner):
        """Matrix crossover: pick random swap point from two parents"""
        child = Matrix(self.rows, self.cols)
        rand_c = random.randrange(self.cols)
        rand_r = random.randrange(self.rows)

        for i in range(self.rows):
            for j in range(self.cols):
                if (i < rand_r) or (i == rand_r and j <= rand_c):
                    child.matrix[i][j] = self.matrix[i][j]
                else:
                    child.matrix[i][j] = partner.matrix[i][j]
        return child

    def clone(self):
        """Creates an exact copy of the matrix"""
        clone = Matrix(self.rows, self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                clone.matrix[i][j] = self.matrix[i][j]
        return clone

    @staticmethod
    def from_array(arr):
        """Converts a 1D list into a 1-column Matrix"""
        n = Matrix(len(arr), 1)
        for i in range(len(arr)):
            n.matrix[i][0] = arr[i]
        return n

    def to_list(self):
        """Flattens a 1-column matrix to a standard Python list"""
        return [row[0] for row in self.matrix]