"""Loading Trucks: sample solution.

Approach: Binary search on the capacity C. For a fixed C, greedily fill each truck as far as weight and count allow; C works iff that uses at most k trucks.
Time: O(n log(sum w))

Reads the input from stdin and prints the answer, as on HackerRank.
"""
import sys
def main():
    d = sys.stdin.buffer.read().split(); n, k, m = int(d[0]), int(d[1]), int(d[2])
    w = list(map(int, d[3:3 + n]))
    def trucks(C):  # greedy: fill each truck as far as weight and count allow
        used, load, cnt = 1, 0, 0
        for x in w:
            if load + x > C or cnt == m:
                used += 1; load = 0; cnt = 0
                if used > k: return False
            load += x; cnt += 1
        return True
    lo, hi = max(w), sum(w)
    while lo < hi:
        mid = (lo + hi) // 2
        if trucks(mid): hi = mid
        else: lo = mid + 1
    print(lo)
main()
