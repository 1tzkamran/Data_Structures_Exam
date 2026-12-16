# ------------------------------------------------------------
# Greedy - Coin Change
# ------------------------------------------------------------
# Goal: pay an amount using as few coins as possible.
# Greedy idea: always take the LARGEST coin that still fits.
#   1) sort coins from largest to smallest -> sort(reverse=True)
#   2) while amount >= coin: take the coin and subtract it
# ------------------------------------------------------------


def coinChange(coins, amount):
    # Do NOT assume the input is sorted: largest coin first
    coins = sorted(coins, reverse=True)

    result = []                     # the coins we used
    for coin in coins:
        # take this coin as many times as it fits
        while amount >= coin:
            amount -= coin
            result.append(coin)

    # if something is left, the amount cannot be paid with these coins
    if amount != 0:
        return None
    return result


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
coins = [1, 2, 5, 20, 50, 100, 10, 1000, 500]
amount = 201
result = coinChange(coins, amount)
print("Coins used:", result)          # [100, 100, 1]
print("Number of coins:", len(result))  # 3

# Greedy is NOT always optimal:
# coins [1, 3, 4], amount 6 -> greedy gives [4, 1, 1] (3 coins),
# but the best answer is [3, 3] (2 coins).
print("Greedy for [1, 3, 4], 6:", coinChange([1, 3, 4], 6))

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(m log m + k) - m = number of coin types (sorting),
#        k = number of coins returned (each while-loop step takes one coin).
# Space: O(m + k) - the sorted copy of the coins and the result list.
