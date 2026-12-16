# ------------------------------------------------------------
# Greedy - Fractional Knapsack
# ------------------------------------------------------------
# Goal: fill a bag of limited capacity with the maximum total value.
# We are allowed to take a FRACTION of an item.
# Greedy idea: take the items with the best value/weight ratio first.
#   1) sort by value/weight ratio, largest first
#   2) take whole items while they fit; take a fraction of the last one
# ------------------------------------------------------------


class Item:
    def __init__(self, weight, value):
        self.weight = weight
        self.value = value
        self.ratio = value / weight     # value for one unit of weight


def knapsackMethod(items, capacity):
    # sort by ratio, highest first (do not assume the input is sorted)
    items = sorted(items, key=lambda x: x.ratio, reverse=True)

    usedCapacity = 0
    totalValue = 0

    for item in items:
        if usedCapacity + item.weight <= capacity:
            # the whole item fits -> take all of it
            usedCapacity += item.weight
            totalValue += item.value
        else:
            # only part of it fits -> take the fraction that fills the bag
            remaining = capacity - usedCapacity
            totalValue += item.ratio * remaining
            usedCapacity = capacity
            break                       # the bag is full

    return totalValue


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
item1 = Item(20, 100)   # ratio 5
item2 = Item(30, 120)   # ratio 4
item3 = Item(10, 60)    # ratio 6
items = [item1, item2, item3]

print("Maximum value:", knapsackMethod(items, 50))   # 240.0
# take item3 (10kg, 60) + item1 (20kg, 100) + 20/30 of item2 (80) = 240

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(n log n) - sorting by ratio; the loop afterwards is O(n).
# Space: O(n) - sorted() creates a new list of the n items.
