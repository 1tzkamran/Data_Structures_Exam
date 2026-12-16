# ------------------------------------------------------------
# Dynamic Programming - Minimum cost to reach the last cell
# ------------------------------------------------------------
# Problem: a 2D grid, every cell has a cost. Start at the top-left cell
# (0, 0) and reach the bottom-right cell. You may only move RIGHT or
# DOWN. Find the minimum total cost of the path (both ends included).
#
# We can reach cell (row, col) only from the cell ABOVE or on the LEFT:
#   cost(row, col) = grid[row][col] + min(cost(row - 1, col), cost(row, col - 1))
#
# Base cases:
#   outside the grid (row < 0 or col < 0) -> infinity (not allowed)
#   (0, 0)                                -> grid[0][0]
# ------------------------------------------------------------
import math


# Memoization (top-down) - call it with the LAST cell
def findMinCostTD(grid, row, col, tempDict):
    # base cases
    if row < 0 or col < 0:
        return math.inf
    if row == 0 and col == 0:
        return grid[0][0]

    key = (row, col)
    # check the dictionary BEFORE computing
    if key not in tempDict:
        fromUp = findMinCostTD(grid, row - 1, col, tempDict)
        fromLeft = findMinCostTD(grid, row, col - 1, tempDict)
        tempDict[key] = grid[row][col] + min(fromUp, fromLeft)
    return tempDict[key]


# Tabulation (bottom-up)
def findMinCostBU(grid):
    rows, cols = len(grid), len(grid[0])
    tb = [[0] * cols for _ in range(rows)]

    for r in range(rows):
        for c in range(cols):
            if r == 0 and c == 0:
                tb[r][c] = grid[0][0]
            elif r == 0:                       # first row: only from the left
                tb[r][c] = grid[r][c] + tb[r][c - 1]
            elif c == 0:                       # first column: only from above
                tb[r][c] = grid[r][c] + tb[r - 1][c]
            else:
                tb[r][c] = grid[r][c] + min(tb[r - 1][c], tb[r][c - 1])
    return tb[rows - 1][cols - 1]


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
grid = [[4, 7, 8, 6, 4],
        [6, 7, 3, 9, 2],
        [3, 8, 1, 2, 4],
        [7, 1, 7, 3, 7],
        [2, 9, 8, 9, 3]]
print("Memoization:", findMinCostTD(grid, 4, 4, {}))   # 36
print("Tabulation: ", findMinCostBU(grid))             # 36

small = [[1, 3, 1],
         [1, 5, 1],
         [4, 2, 1]]
print("Tabulation small grid:", findMinCostBU(small))  # 7  (1 -> 3 -> 1 -> 1 -> 1)

# ------------------------------------------------------------
# Complexity  (R = rows, C = columns)
# ------------------------------------------------------------
# Memoization: Time O(R * C)  - every cell is computed only once.
#              Space O(R * C) - the dictionary (+ O(R + C) call stack).
# Tabulation:  Time O(R * C)  - two nested loops over the grid.
#              Space O(R * C) - the 2D table "tb".
# (Plain recursion would be O(2^(R + C)).)
