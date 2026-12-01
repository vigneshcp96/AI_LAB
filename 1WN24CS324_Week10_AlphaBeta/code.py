import math


def alphabeta(depth, node_index, is_max, values, alpha, beta, branch_factor):
  if depth == 0:
    return values[node_index]

  if is_max:
    best = -math.inf
    for i in range(branch_factor):
      val = alphabeta(
          depth - 1,
          node_index * branch_factor + i,
          False,
          values,
          alpha,
          beta,
          branch_factor,
      )
      best = max(best, val)
      alpha = max(alpha, best)
      if beta <= alpha:
        break
    return best
  else:
    best = math.inf
    for i in range(branch_factor):
      val = alphabeta(
          depth - 1,
          node_index * branch_factor + i,
          True,
          values,
          alpha,
          beta,
          branch_factor,
      )
      best = min(best, val)
      beta = min(beta, best)
      if beta <= alpha:
        break
    return best


if __name__ == "__main__":
  depth = int(input("Enter depth of tree : "))
  branch_factor = int(input("Enter no. of children per node : "))
  num_leaves = branch_factor**depth
  print(f"Enter {num_leaves} leaf node values :")
  leaves = list(map(int, input().split()))

  optimal_value = alphabeta(
      depth, 0, True, leaves, -math.inf, math.inf, branch_factor
  )
  print(f"Optimal Value : {optimal_value}")