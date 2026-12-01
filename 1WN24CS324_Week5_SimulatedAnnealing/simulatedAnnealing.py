import math
import random


def calculate_energy(state):
  conflicts = 0
  n = len(state)
  for i in range(n):
    for j in range(i + 1, n):
      if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
        conflicts += 1
  return conflicts


def get_neighbor(state):
  neighbor = list(state)
  col = random.randint(0, 7)
  current_row = state[col]

  new_row = random.choice([r for r in range(8) if r != current_row])
  neighbor[col] = new_row
  return neighbor


def simulated_annealing(
    initial_state, initial_temp=10.0, cooling_rate=0.99, max_steps=10000
):
  current_state = list(initial_state)
  current_energy = calculate_energy(current_state)
  temp = initial_temp

  for step in range(max_steps):
    if current_energy == 0:
      return current_state, step

    neighbor = get_neighbor(current_state)
    neighbor_energy = calculate_energy(neighbor)

    d_energy = neighbor_energy - current_energy

    if d_energy < 0:
      current_state = neighbor
      current_energy = neighbor_energy
    else:
      acceptance_probability = math.exp(-d_energy / temp)
      if random.random() < acceptance_probability:
        current_state = neighbor
        current_energy = neighbor_energy

    temp *= cooling_rate

  return current_state, max_steps


def print_board(state):
  for row in range(8):
    line = ""
    for col in range(8):
      if state[col] == row:
        line += " Q "
      else:
        line += " . "
    print(line)


if __name__ == "__main__":
  initial_state = [random.randint(0, 7) for _ in range(8)]
  print(
      f"Initial state: {initial_state} with"
      f" {calculate_energy(initial_state)} conflicts.\n"
  )

  solution, steps = simulated_annealing(initial_state)
  final_energy = calculate_energy(solution)

  print(f"Finished in {steps} steps.")
  print(f"Final state: {solution} with {final_energy} conflicts.\n")

  if final_energy == 0:
    print("Found a valid solution:")
    print_board(solution)
  else:
    print("Did not find a perfect solution within maximum steps.")