# ------------------------------------------------------------
# Dynamic Programming - Fibonacci
# ------------------------------------------------------------
# Numbering used in the lab: F(1) = 0, F(2) = 1, F(3) = 1, F(4) = 2, ...
# Recurrence: F(n) = F(n-1) + F(n-2)
#
# Plain recursion solves the same subproblems again and again -> O(2^n).
# DP solves every subproblem only ONCE -> O(n).
#   - Memoization (top-down): recursion + save results in a dictionary
#   - Tabulation (bottom-up): fill a list from the base cases upwards
# ------------------------------------------------------------


# Plain recursion (for comparison only - very slow for big n)
def fibRecursive(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    return fibRecursive(n - 1) + fibRecursive(n - 2)


# Memoization (top-down)
def fibMemo(n, memo):
    # base cases
    if n == 1:
        return 0
    if n == 2:
        return 1
    # check the dictionary BEFORE computing
    if n not in memo:
        # compute once, SAVE it, and pass the SAME dictionary down
        memo[n] = fibMemo(n - 1, memo) + fibMemo(n - 2, memo)
    return memo[n]


# Tabulation (bottom-up)
def fibonacciTab(n):
    tb = [0, 1]                         # base values: F(1)=0 -> tb[0], F(2)=1 -> tb[1]
    for i in range(2, n + 1):           # start right after the base values
        tb.append(tb[i - 1] + tb[i - 2])
    return tb[n - 1]                    # F(n) is stored at index n-1


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
print("Plain recursion F(10):", fibRecursive(10))   # 34
print("Memoization    F(10):", fibMemo(10, {}))     # 34
print("Tabulation     F(10):", fibonacciTab(10))    # 34
print("Memoization    F(1):", fibMemo(1, {}))       # 0
print("Tabulation     F(1):", fibonacciTab(1))      # 0
print("Tabulation     F(50):", fibonacciTab(50))    # 7778742049

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Plain recursion: Time O(2^n) - every call makes two more calls.
#                  Space O(n)  - depth of the call stack.
# Memoization:     Time O(n)   - each F(k) is computed once and saved.
#                  Space O(n)  - the dictionary + the recursion call stack.
# Tabulation:      Time O(n)   - one loop from 2 to n.
#                  Space O(n)  - the table "tb" holds n values (no recursion).
