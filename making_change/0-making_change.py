#!/usr/bin/python3
"""Module for solving the coin change problem."""


def makeChange(coins, total):
    """Return the minimum number of coins needed to meet total."""
    if total <= 0:
        return 0

    coins = sorted(set(c for c in coins if c <= total), reverse=True)

    if not coins:
        return -1

    if total % coins[0] == 0:
        return total // coins[0]

    dp = [total + 1] * (total + 1)
    dp[0] = 0

    for coin in coins:
        for amount in range(coin, total + 1):
            candidate = dp[amount - coin] + 1
            if candidate < dp[amount]:
                dp[amount] = candidate

    return dp[total] if dp[total] <= total else -1
