# ------------------------------------------------------------
# Dynamic Programming - Convert one string to another (Edit Distance)
# ------------------------------------------------------------
# Problem: what is the minimum number of operations to turn s1 into s2?
# Allowed operations: insert, delete, replace (one character each).
#
# Compare s1[i] and s2[j]:
#   - equal      -> no operation, move both: f(i + 1, j + 1)
#   - not equal  -> 1 + min of
#         delete  s1[i]          -> f(i + 1, j)
#         insert  s2[j] into s1  -> f(i, j + 1)
#         replace s1[i] by s2[j] -> f(i + 1, j + 1)
#
# Base cases:
#   s1 is finished -> insert the rest of s2  -> len(s2) - j
#   s2 is finished -> delete the rest of s1  -> len(s1) - i
# ------------------------------------------------------------


# Memoization (top-down)
def findMinOperationTD(s1, s2, index1, index2, tempDict):
    # base cases
    if index1 == len(s1):
        return len(s2) - index2
    if index2 == len(s2):
        return len(s1) - index1

    key = (index1, index2)
    # check the dictionary BEFORE computing
    if key not in tempDict:
        if s1[index1] == s2[index2]:
            tempDict[key] = findMinOperationTD(s1, s2, index1 + 1, index2 + 1, tempDict)
        else:
            deleteOp = findMinOperationTD(s1, s2, index1 + 1, index2, tempDict)
            insertOp = findMinOperationTD(s1, s2, index1, index2 + 1, tempDict)
            replaceOp = findMinOperationTD(s1, s2, index1 + 1, index2 + 1, tempDict)
            tempDict[key] = 1 + min(deleteOp, insertOp, replaceOp)
    return tempDict[key]


# Tabulation (bottom-up)
def findMinOperationBU(s1, s2):
    n, m = len(s1), len(s2)
    # tb[i][j] = min operations to turn s1[i:] into s2[j:]
    tb = [[0] * (m + 1) for _ in range(n + 1)]

    # base cases: one of the strings is finished
    for i in range(n + 1):
        tb[i][m] = n - i          # delete the rest of s1
    for j in range(m + 1):
        tb[n][j] = m - j          # insert the rest of s2

    # fill from the END of both strings backwards
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            if s1[i] == s2[j]:
                tb[i][j] = tb[i + 1][j + 1]
            else:
                tb[i][j] = 1 + min(tb[i + 1][j],       # delete
                                   tb[i][j + 1],       # insert
                                   tb[i + 1][j + 1])   # replace
    return tb[0][0]


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
print("Memoization table -> tbrgt:", findMinOperationTD("table", "tbrgt", 0, 0, {}))  # 4
print("Tabulation  table -> tbrgt:", findMinOperationBU("table", "tbrgt"))           # 4
print("Tabulation  catch -> carch:", findMinOperationBU("catch", "carch"))           # 1
print("Tabulation  kitten -> sitting:", findMinOperationBU("kitten", "sitting"))     # 3
print("Tabulation  '' -> abc:", findMinOperationBU("", "abc"))                       # 3

# ------------------------------------------------------------
# Complexity  (n = len(s1), m = len(s2))
# ------------------------------------------------------------
# Memoization: Time O(n * m)  - every pair (i, j) is computed only once.
#              Space O(n * m) - the dictionary (+ O(n + m) call stack).
# Tabulation:  Time O(n * m)  - two nested loops.
#              Space O(n * m) - the 2D table "tb".
# (Plain recursion would be O(3^(n + m)).)
