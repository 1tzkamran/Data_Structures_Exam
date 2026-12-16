# ------------------------------------------------------------
# Dynamic Programming - Number Factor
# ------------------------------------------------------------
# Problem: in how many ways can we write n as a sum of 1, 3 and 4?
# (order matters, e.g. 4 = 1+3 and 3+1 are different ways)
#
# Recurrence: ways(n) = ways(n-1) + ways(n-3) + ways(n-4)
# (the last number in the sum is either 1, 3 or 4)
#
# Base cases:
#   n = 0, 1, 2 -> 1 way    (0 = empty sum, 1 = 1, 2 = 1+1)
#   n = 3       -> 2 ways   (1+1+1, 3)
# ------------------------------------------------------------


# Memoization (top-down)
def numberFactorTD(n, tempDict):
    # base cases
    if n in (0, 1, 2):
        return 1
    if n == 3:
        return 2
    # check the dictionary BEFORE computing
    if n not in tempDict:
        subP1 = numberFactorTD(n - 1, tempDict)   # last number is 1
        subP2 = numberFactorTD(n - 3, tempDict)   # last number is 3
        subP3 = numberFactorTD(n - 4, tempDict)   # last number is 4
        tempDict[n] = subP1 + subP2 + subP3        # save the result
    return tempDict[n]


# Tabulation (bottom-up)
def numberFactor(n):
    tb = [1, 1, 1, 2]                 # base values for n = 0, 1, 2, 3
    for i in range(4, n + 1):         # start right after the base values
        tb.append(tb[i - 1] + tb[i - 3] + tb[i - 4])
    return tb[n]                      # here index i = n


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
print("Memoization  ways(4):", numberFactorTD(4, {}))   # 4
print("Tabulation   ways(4):", numberFactor(4))         # 4
print("Memoization  ways(5):", numberFactorTD(5, {}))   # 6
print("Tabulation   ways(5):", numberFactor(5))         # 6
print("Tabulation   ways(10):", numberFactor(10))       # 64
print("Tabulation   ways(2):", numberFactor(2))         # 1

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Memoization: Time O(n)  - every ways(k) is computed only once.
#              Space O(n) - the dictionary + the recursion call stack.
# Tabulation:  Time O(n)  - one loop from 4 to n.
#              Space O(n) - the table "tb" holds n + 1 values.
# (Plain recursion would be O(3^n) because each call makes 3 more calls.)
