"""Run Compression: sample solution.

Approach: Single pass over the runs.
Time: O(n)

Reads the input from stdin and prints the answer, as on HackerRank.
"""
import sys
def main():
    data = sys.stdin.read().split()
    s, k = data[0], int(data[1])
    n, i, parts = len(s), 0, []
    while i < n:
        j = i
        while j < n and s[j] == s[i]:
            j += 1
        L = j - i
        parts.append(s[i] + str(L) if L >= k else s[i:j])
        i = j
    sys.stdout.write("".join(parts) + "\n")
main()
