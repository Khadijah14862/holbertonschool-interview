#!/usr/bin/python3
"""Module for solving the coin change problem."""


def makeChange(coins, total):
    """Return the fewest number of coins needed to meet total."""
    if total <= 0:
        return 0

    dp = [total + 1] * (total + 1)
    dp[0] = 0

    for coin in set(coins):
        for amount in range(coin, total + 1):
            candidate = dp[amount - coin] + 1
            if candidate < dp[amount]:
                dp[amount] = candidate

    return dp[total] if dp[total] <= total else -1
