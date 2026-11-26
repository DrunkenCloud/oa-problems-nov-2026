"""Smooth Sequences: sample solution.

Approach: DP over positions: ways[v] = number of valid prefixes ending at value v. The next row sums the previous row over [v - d, v + d], which a prefix sum makes O(1) per value.
Time: O(n * m)

Reads the input from stdin and prints the answer, as on HackerRank.
"""
import sys
from itertools import accumulate
MOD = 10**9 + 7
def main():
    it = map(int, sys.stdin.buffer.read().split())
    n, m, d = next(it), next(it), next(it)
    l, r = next(it), next(it)
    dp = [0] * (m + 1)                       # dp[v]: ways ending at value v (1-based)
    for v in range(l, r + 1): dp[v] = 1
    for _ in range(n - 1):
        l, r = next(it), next(it)
        P = list(accumulate(dp))             # P[x] = dp[0] + ... + dp[x], dp[0] = 0
        new = [0] * (m + 1)
        for v in range(l, r + 1):
            hi = v + d if v + d < m else m
            lo = v - d - 1
            new[v] = (P[hi] - (P[lo] if lo > 0 else 0)) % MOD
        dp = new
    print(sum(dp) % MOD)
main()
