"""
DEBUG SCRIPT - Run this to diagnose why your snake isn't learning
"""

print("🔍 SNAKE AI DIAGNOSTICS")
print("=" * 60)

# Test 1: Check if files are present
print("\n1. Checking files...")
import os

required_files = ['Snake.py', 'NeuralNet.py', 'Matrix.py', 'Food.py', 'population.py']
for f in required_files:
    exists = os.path.exists(f)
    print(f"   {f}: {'✓' if exists else '✗ MISSING'}")

# Test 2: Check imports
print("\n2. Testing imports...")
try:
    from Snake import Snake, HIDDEN_LAYERS, HIDDEN_NODES

    print("   Snake: ✓")
except Exception as e:
    print(f"   Snake: ✗ {e}")
    exit(1)

try:
    from NeuralNet import NeuralNet

    print("   NeuralNet: ✓")
except Exception as e:
    print(f"   NeuralNet: ✗ {e}")
    exit(1)

try:
    from population import Population

    print("   Population: ✓")
except Exception as e:
    print(f"   Population: ✗ {e}")
    exit(1)

# Test 3: Create a snake and check brain
print("\n3. Testing Snake creation...")
try:
    snake = Snake()
    print(f"   Snake created: ✓")
    print(f"   Has brain: {'✓' if snake.brain else '✗'}")
    print(
        f"   Brain architecture: {snake.brain.i_nodes} → {snake.brain.h_nodes}x{snake.brain.h_layers} → {snake.brain.o_nodes}")
    print(f"   Starting position: ({snake.head.x}, {snake.head.y})")
    print(f"   Starting velocity: ({snake.x_vel}, {snake.y_vel})")
except Exception as e:
    print(f"   ✗ Error: {e}")
    import traceback

    traceback.print_exc()
    exit(1)

# Test 4: Check vision system
print("\n4. Testing vision system...")
try:
    snake.look()
    print(f"   Vision array length: {len(snake.vision)} (should be 24)")
    if len(snake.vision) != 24:
        print(f"   ✗ PROBLEM: Vision should be 24, got {len(snake.vision)}")
    else:
        print(f"   Vision values sample: {[round(v, 2) for v in snake.vision[:6]]}...")
        print("   ✓")
except Exception as e:
    print(f"   ✗ Error: {e}")
    import traceback

    traceback.print_exc()

# Test 5: Check brain output
print("\n5. Testing neural network...")
try:
    snake.think()
    print(f"   Decision array: {[round(d, 2) for d in snake.decision]}")
    max_idx = snake.decision.index(max(snake.decision))
    directions = ['UP', 'DOWN', 'LEFT', 'RIGHT']
    print(f"   Chosen direction: {directions[max_idx]}")
    print(f"   Velocity after think: ({snake.x_vel}, {snake.y_vel})")

    if snake.x_vel == 0 and snake.y_vel == 0:
        print(f"   ⚠️  WARNING: Snake is not moving!")
    else:
        print("   ✓")
except Exception as e:
    print(f"   ✗ Error: {e}")
    import traceback

    traceback.print_exc()

# Test 6: Simulate a few moves
print("\n6. Simulating 5 moves...")
try:
    for i in range(5):
        old_pos = (snake.head.x, snake.head.y)
        snake.look()
        snake.think()
        snake.move()
        new_pos = (snake.head.x, snake.head.y)
        moved = old_pos != new_pos
        print(
            f"   Move {i + 1}: {old_pos} → {new_pos} {'✓' if moved else '✗ NO MOVEMENT'} | Score: {snake.score} | Dead: {snake.dead}")
        if snake.dead:
            print(f"   Snake died on move {i + 1}")
            break
except Exception as e:
    print(f"   ✗ Error: {e}")
    import traceback

    traceback.print_exc()

# Test 7: Test population
print("\n7. Testing Population...")
try:
    pop = Population(10)  # Small test population
    print(f"   Population created: ✓ ({len(pop.snakes)} snakes)")
    print(f"   Best snake exists: {'✓' if pop.best_snake else '✗'}")

    # Run one generation
    print("   Running one generation...")
    moves = 0
    while not pop.done() and moves < 1000:
        pop.update()
        moves += 1

    print(f"   Generation completed after {moves} moves")
    print(f"   Best score this gen: {max(s.score for s in pop.snakes)}")

    if max(s.score for s in pop.snakes) == 0:
        print("   ✗ PROBLEM: All snakes scored 0!")
    else:
        print("   ✓ At least one snake scored!")

except Exception as e:
    print(f"   ✗ Error: {e}")
    import traceback

    traceback.print_exc()

print("\n" + "=" * 60)
print("DIAGNOSIS COMPLETE")
print("\nIf you see any ✗ marks above, that's the problem!")
print("Share the output with me for help debugging.")