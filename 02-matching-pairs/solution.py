"""Matching Pairs: sample solution.

Approach: Rewrite a_i + i = a_j - j as two keys; count earlier a_i + i values in a hash map while scanning j. The answer can exceed 2^31.
Time: O(n)

Reads the input from stdin and prints the answer, as on HackerRank.
"""
import sys
def main():
    d = sys.stdin.buffer.read().split(); n = int(d[0]); a = d[1:1 + n]
    seen, ans = {}, 0
    for j in range(1, n + 1):
        v = int(a[j - 1])
        ans += seen.get(v - j, 0)          # left partners i < j with a_i + i == a_j - j
        seen[v + j] = seen.get(v + j, 0) + 1
    print(ans)
main()
