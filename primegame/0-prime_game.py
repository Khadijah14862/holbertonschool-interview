#!/usr/bin/python3
"""Module for determining the winner of the prime game."""


def isWinner(x, nums):
    """Return the player who wins the most prime game rounds."""
    if x <= 0 or not nums:
        return None

    rounds = nums[:x]
    limit = max(1, max(rounds))
    primes = [True] * (limit + 1)
    primes[0] = primes[1] = False

    p = 2
    while p * p <= limit:
        if primes[p]:
            for multiple in range(p * p, limit + 1, p):
                primes[multiple] = False
        p += 1

    counts = [0] * (limit + 1)
    for i in range(2, limit + 1):
        counts[i] = counts[i - 1] + primes[i]

    maria = 0
    ben = 0

    for n in rounds:
        if n > 1 and counts[n] % 2:
            maria += 1
        else:
            ben += 1

    if maria == ben:
        return None

    return "Maria" if maria > ben else "Ben"
