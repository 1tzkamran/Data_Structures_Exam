# ------------------------------------------------------------
# Dynamic Programming - House Robber
# ------------------------------------------------------------
# Problem: houses stand in a row, each holds some money.
# You cannot rob two ADJACENT houses. What is the maximum money?
#
# At house i we have two choices:
#   1) rob it   -> houses[i] + best from house i + 2
#   2) skip it  -> best from house i + 1
# Recurrence: rob(i) = max(houses[i] + rob(i + 2), rob(i + 1))
#
# Base case: i >= len(houses) -> 0 (no houses left)
# ------------------------------------------------------------


# Memoization (top-down)
def houseRobberTD(houses, currentIndex, tempDict):
    # base case: we walked past the last house
    if currentIndex >= len(houses):
        return 0
    # check the dictionary BEFORE computing
    if currentIndex not in tempDict:
        stealCurrent = houses[currentIndex] + houseRobberTD(houses, currentIndex + 2, tempDict)
        skipCurrent = houseRobberTD(houses, currentIndex + 1, tempDict)
        tempDict[currentIndex] = max(stealCurrent, skipCurrent)   # save the result
    return tempDict[currentIndex]


# Tabulation (bottom-up)
def houseRobberBU(houses):
    n = len(houses)
    # tb[i] = best money from house i to the end
    # two extra zeros so tb[i + 1] and tb[i + 2] always exist
    tb = [0] * (n + 2)
    for i in range(n - 1, -1, -1):        # fill from the LAST house backwards
        tb[i] = max(houses[i] + tb[i + 2], tb[i + 1])
    return tb[0]


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
houses = [6, 7, 1, 30, 8, 2, 4]
print("Memoization:", houseRobberTD(houses, 0, {}))   # 41  (7 + 30 + 4)
print("Tabulation: ", houseRobberBU(houses))          # 41
print("Tabulation [2, 7, 9, 3, 1]:", houseRobberBU([2, 7, 9, 3, 1]))  # 12 (2 + 9 + 1)
print("Tabulation []:", houseRobberBU([]))            # 0

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Memoization: Time O(n)  - every index is computed only once.
#              Space O(n) - the dictionary + the recursion call stack.
# Tabulation:  Time O(n)  - one loop over the houses.
#              Space O(n) - the table "tb".
# (Plain recursion would be O(2^n) because each call makes 2 more calls.)
