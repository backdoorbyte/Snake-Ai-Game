import numpy as np
import random
from Matrix import Matrix
import pygame
import math


class NeuralNet:
    def __init__(self, input_nodes, hidden_nodes, output_nodes, hidden_layers):
        self.i_nodes = input_nodes
        self.h_nodes = hidden_nodes
        self.o_nodes = output_nodes
        self.h_layers = hidden_layers

        # Initialize weights with bias (+1 col)
        self.weights = []

        # Input to first hidden layer
        self.weights.append(Matrix(self.h_nodes, self.i_nodes + 1))

        # Hidden to hidden layers
        for _ in range(1, self.h_layers):
            self.weights.append(Matrix(self.h_nodes, self.h_nodes + 1))

        # Last hidden to output layer
        self.weights.append(Matrix(self.o_nodes, self.h_nodes + 1))

        # Randomize all initial weights
        for w in self.weights:
            w.randomize()

    def mutate(self, mutation_rate):
        """Mutate all weight matrices """
        for w in self.weights:
            w.mutate(mutation_rate)

    def output(self, inputs_arr):
        """Feedforward: Calculate output from inputs"""
        # Convert input list to single column matrix
        inputs = Matrix.from_array(inputs_arr)
        curr_bias = inputs.add_bias()

        # Process through hidden layers
        for i in range(self.h_layers):
            hidden_ip = self.weights[i].dot(curr_bias)
            hidden_op = hidden_ip.activate()
            curr_bias = hidden_op.add_bias()

        # Final output layer
        output_ip = self.weights[-1].dot(curr_bias)
        output = output_ip.activate()

        return output.to_list()

    def crossover(self, partner):
        """Genetic crossover between two neural networks [cite: 363-364]"""
        child = NeuralNet(self.i_nodes, self.h_nodes, self.o_nodes, self.h_layers)
        for i in range(len(self.weights)):
            child.weights[i] = self.weights[i].crossover(partner.weights[i])
        return child

    def clone(self):
        """Create an exact copy of this neural network [cite: 365-367]"""
        clone = NeuralNet(self.i_nodes, self.h_nodes, self.o_nodes, self.h_layers)
        for i in range(len(self.weights)):
            clone.weights[i] = self.weights[i].clone()
        return clone

    def load(self, weight_matrices):
        """Load specific weights (for model loading) [cite: 368]"""
        for i in range(len(self.weights)):
            self.weights[i] = weight_matrices[i]

    def show(self, screen, x, y, w, h, vision=None, decision=None):
        """
        Draw the neural network visualization.
        x, y = top-left position
        w, h = drawing width & height
        vision = input values (optional)
        decision = output values (optional)
        """

        layers = []

        # Input layer
        layers.append(self.i_nodes)

        # Hidden layers
        for _ in range(self.h_layers):
            layers.append(self.h_nodes)

        # Output layer
        layers.append(self.o_nodes)

        layer_count = len(layers)
        layer_spacing = w / (layer_count - 1)

        neuron_positions = []

        # -----------------------------------
        # Calculate neuron positions
        # -----------------------------------
        for i, nodes in enumerate(layers):
            layer_x = x + i * layer_spacing
            layer_positions = []

            node_spacing = h / (nodes + 1)

            for j in range(nodes):
                layer_y = y + (j + 1) * node_spacing
                layer_positions.append((layer_x, layer_y))

            neuron_positions.append(layer_positions)

        # -----------------------------------
        # Draw connections
        # -----------------------------------
        for l in range(len(self.weights)):
            weight_matrix = self.weights[l]

            for i in range(weight_matrix.rows):
                for j in range(weight_matrix.cols - 1):  # ignore bias weight

                    weight = weight_matrix.matrix[i][j]

                    start_pos = neuron_positions[l][j]
                    end_pos = neuron_positions[l + 1][i]

                    # Blue = positive, Red = negative
                    if weight > 0:
                        color = (0, 0, 255)
                    else:
                        color = (255, 0, 0)

                    thickness = max(1, int(abs(weight) * 3))

                    pygame.draw.line(screen, color, start_pos, end_pos, thickness)

        # -----------------------------------
        # Draw neurons
        # -----------------------------------
        for l, layer in enumerate(neuron_positions):
            for i, pos in enumerate(layer):

                color = (255, 255, 255)

                # Highlight selected output neuron
                if decision and l == len(neuron_positions) - 1:
                    max_index = decision.index(max(decision))
                    if i == max_index:
                        color = (0, 255, 0)

                pygame.draw.circle(screen, color,
                                   (int(pos[0]), int(pos[1])), 10)