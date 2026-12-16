# ------------------------------------------------------------
# Dynamic Programming - Longest Common Subsequence (LCS)
# ------------------------------------------------------------
# Problem: find the length of the longest sequence of characters that
# appears in BOTH strings in the same order (not necessarily next to
# each other). Example: "elephant" and "erepat" -> "eepat" (length 5)
#
# Compare s1[i] and s2[j]:
#   - equal     -> 1 + f(i + 1, j + 1)
#   - not equal -> max(f(i + 1, j), f(i, j + 1))   (skip one character)
#
# Base case: one of the strings is finished -> 0
# ------------------------------------------------------------


# Memoization (top-down)
def findLCSTD(s1, s2, index1, index2, tempDict):
    # base case
    if index1 == len(s1) or index2 == len(s2):
        return 0

    key = (index1, index2)
    # check the dictionary BEFORE computing
    if key not in tempDict:
        if s1[index1] == s2[index2]:
            tempDict[key] = 1 + findLCSTD(s1, s2, index1 + 1, index2 + 1, tempDict)
        else:
            skip1 = findLCSTD(s1, s2, index1 + 1, index2, tempDict)   # skip s1[i]
            skip2 = findLCSTD(s1, s2, index1, index2 + 1, tempDict)   # skip s2[j]
            tempDict[key] = max(skip1, skip2)
    return tempDict[key]


# Tabulation (bottom-up)
def findLCSBU(s1, s2):
    n, m = len(s1), len(s2)
    # tb[i][j] = LCS of s1[i:] and s2[j:]
    # the last row and column stay 0 (base case: a string is finished)
    tb = [[0] * (m + 1) for _ in range(n + 1)]

    # fill from the END of both strings backwards
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            if s1[i] == s2[j]:
                tb[i][j] = 1 + tb[i + 1][j + 1]
            else:
                tb[i][j] = max(tb[i + 1][j], tb[i][j + 1])
    return tb[0][0]


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
print("Memoization elephant / erepat:", findLCSTD("elephant", "erepat", 0, 0, {}))  # 5
print("Tabulation  elephant / erepat:", findLCSBU("elephant", "erepat"))           # 5
print("Tabulation  ABCBDAB / BDCABA:", findLCSBU("ABCBDAB", "BDCABA"))             # 4
print("Tabulation  abc / xyz:", findLCSBU("abc", "xyz"))                           # 0

# ------------------------------------------------------------
# Complexity  (n = len(s1), m = len(s2))
# ------------------------------------------------------------
# Memoization: Time O(n * m)  - every pair (i, j) is computed only once.
#              Space O(n * m) - the dictionary (+ O(n + m) call stack).
# Tabulation:  Time O(n * m)  - two nested loops.
#              Space O(n * m) - the 2D table "tb".
# (Plain recursion would be O(2^(n + m)).)
