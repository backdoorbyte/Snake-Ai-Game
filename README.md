# 🐍 Snake AI – Neural Network & Genetic Algorithm

This project implements a self-learning Snake AI that learns to play the classic Snake game using **Neural Networks** and **Evolutionary (Genetic) Algorithms**.

Instead of being manually programmed, the snake improves its behavior across generations by evolving better neural network weights based on fitness performance.

---
## 🎮 Demo

![Snake AI Demo](snake.gif)

## 🚀 Features

- 🧠 Neural Network–controlled snake
- 👀 Vision system detecting food, body, and walls in 8 directions
- 🧬 Genetic Algorithm (mutation-based evolution)
- 📈 Fitness-based learning across generations
- 🎯 Automatic decision making (Up / Down / Left / Right)
- 📊 Live statistics:
  - Current Score
  - High Score
  - Generation Count
  - Mutation Rate
  - Best Fitness
- ⚡ Starvation limit (500 moves without food → next generation)
- 🎨 Neural network visualization

---

## 🛠️ Technologies Used

- Python
- Pygame
- Matplotlib (evolution graph visualization)
- Custom Neural Network implementation
- Genetic Algorithm

---

## 🧠 How It Works

1. Each snake is controlled by a neural network.
2. The snake observes its environment using directional vision inputs.
3. The neural network decides movement direction.
4. Fitness is calculated based on survival time and food collected.
5. The best-performing brain is cloned and mutated to create the next generation.
6. Over time, the AI learns improved strategies.

---

## ▶️ Run the Project

```bash
pip install pygame matplotlib
python SnakeAI.py
