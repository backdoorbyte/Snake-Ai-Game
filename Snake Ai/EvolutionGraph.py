import matplotlib.pyplot as plt


class EvolutionGraph:
    def __init__(self, evolution_data):
        """
        Takes the 'evolution' list (scores per generation) and displays the graph.
        """
        self.data = evolution_data
        self.show_graph()

    def show_graph(self):
        if not self.data:
            print("No evolution data to display yet.")
            return

        plt.figure(figsize=(10, 6))

        # Plotting the scores
        plt.plot(self.data, marker='o', linestyle='-', color='b', label='Best Score')

        # Formatting according to original PApplet logic
        plt.title("Snake AI Evolution Progress")
        plt.xlabel("Generation")
        plt.ylabel("Score")

        # Setting limits similar to the PApplet translate/xbuff logic
        plt.xlim(0, max(50, len(self.data)))
        plt.ylim(0, max(200, max(self.data) if self.data else 0))

        plt.grid(True, which='both', linestyle='--', alpha=0.5)
        plt.legend()

        # This will open the graph in a separate window
        plt.show()

# Usage Example:
# graph = EvolutionGraph(evolution_list)