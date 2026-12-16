# ------------------------------------------------------------
# Dynamic Programming - 0/1 Knapsack
# ------------------------------------------------------------
# Problem: fill a bag of limited capacity with the maximum total profit.
# Each item is taken WHOLE or not at all (no fractions, unlike greedy).
#
# At item i we have two choices:
#   1) take it (only if it fits) -> profit[i] + f(i + 1, capacity - weight[i])
#   2) skip it                   -> f(i + 1, capacity)
# Recurrence: f(i, c) = max(take, skip)
#
# Base case: no items left or capacity is 0 -> 0
# ------------------------------------------------------------


class Item:
    def __init__(self, profit, weight):
        self.profit = profit
        self.weight = weight


# Memoization (top-down)
def zoKnapsackTD(items, capacity, currentIndex, tempDict):
    # base cases
    if currentIndex >= len(items) or capacity <= 0:
        return 0

    key = (currentIndex, capacity)
    # check the dictionary BEFORE computing
    if key not in tempDict:
        item = items[currentIndex]
        take = 0
        if item.weight <= capacity:   # take it only if it fits
            take = item.profit + zoKnapsackTD(items, capacity - item.weight, currentIndex + 1, tempDict)
        skip = zoKnapsackTD(items, capacity, currentIndex + 1, tempDict)
        tempDict[key] = max(take, skip)
    return tempDict[key]


# Tabulation (bottom-up)
def zoKnapsackBU(items, capacity):
    n = len(items)
    # tb[i][c] = best profit using the first i items with capacity c
    tb = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        item = items[i - 1]
        for c in range(capacity + 1):
            skip = tb[i - 1][c]
            take = 0
            if item.weight <= c:
                take = item.profit + tb[i - 1][c - item.weight]
            tb[i][c] = max(take, skip)
    return tb[n][capacity]


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
mango = Item(31, 3)
apple = Item(26, 1)
orange = Item(17, 2)
banana = Item(72, 5)
items = [mango, apple, orange, banana]

print("Memoization capacity 7:", zoKnapsackTD(items, 7, 0, {}))   # 98  (apple + banana)
print("Tabulation  capacity 7:", zoKnapsackBU(items, 7))          # 98
print("Tabulation  capacity 6:", zoKnapsackBU(items, 6))          # 98  (apple + banana)
print("Tabulation  capacity 4:", zoKnapsackBU(items, 4))          # 57  (mango + apple)
print("Tabulation  capacity 0:", zoKnapsackBU(items, 0))          # 0

# ------------------------------------------------------------
# Complexity  (n = number of items, C = capacity)
# ------------------------------------------------------------
# Memoization: Time O(n * C)  - every pair (i, c) is computed only once.
#              Space O(n * C) - the dictionary (+ O(n) call stack).
# Tabulation:  Time O(n * C)  - two nested loops.
#              Space O(n * C) - the 2D table "tb".
# (Plain recursion would be O(2^n): take or skip every item.)
