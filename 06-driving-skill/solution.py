"""Driving Skill: sample solution.

Approach: Offline union-find: sort roads by difficulty and questions by skill, add roads as the skill grows, answer each question with the size of u's component, then restore the original question order.
Time: O((m + q) log(m + q))

Reads the input from stdin and prints the answer, as on HackerRank.
"""
import sys
def main():
    d = sys.stdin.buffer.read().split(); n, m, q = int(d[0]), int(d[1]), int(d[2])
    E = sorted((int(d[3 + 3 * i + 2]), int(d[3 + 3 * i]), int(d[3 + 3 * i + 1])) for i in range(m))   # roads by difficulty
    base = 3 + 3 * m
    Q = sorted((int(d[base + 2 * j + 1]), int(d[base + 2 * j]), j) for j in range(q))                  # questions by skill
    parent = list(range(n + 1)); size = [1] * (n + 1)
    def find(x):                                   # path halving: every node on the way jumps to its grandparent
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    ans = [0] * q; e = 0
    for w, u, j in Q:                              # skill only goes up, so roads are only ever added
        while e < m and E[e][0] <= w:
            a, b = find(E[e][1]), find(E[e][2]); e += 1
            if a != b:
                if size[a] < size[b]: a, b = b, a  # union by size: small group goes under the big one
                parent[b] = a; size[a] += size[b]
        ans[j] = size[find(u)]                     # store at the question's ORIGINAL position
    sys.stdout.write("\n".join(map(str, ans)) + "\n")
main()
