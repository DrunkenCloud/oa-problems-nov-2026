"""Farthest From a Station: sample solution.

Approach: Multi-source BFS: start the queue with every station at distance 0. The last open cell dequeued is the farthest one. One BFS per station is too slow with thousands of stations.
Time: O(R * C)

Reads the input from stdin and prints the answer, as on HackerRank.
"""
import sys
def main():
    data = sys.stdin.buffer.read().split()
    R, C = int(data[0]), int(data[1])
    grid = b"".join(data[2:2 + R])            # flat: cell (r, c) -> r*C + c
    N = R * C
    dist = [-1] * N
    q = [i for i in range(N) if grid[i] == 83]  # 'S'
    for i in q: dist[i] = 0
    WALL = 35                                   # '#'
    head = 0
    while head < len(q):
        i = q[head]; head += 1
        d = dist[i] + 1; c = i % C
        if i >= C and dist[i - C] < 0 and grid[i - C] != WALL: dist[i - C] = d; q.append(i - C)
        if i + C < N and dist[i + C] < 0 and grid[i + C] != WALL: dist[i + C] = d; q.append(i + C)
        if c > 0 and dist[i - 1] < 0 and grid[i - 1] != WALL: dist[i - 1] = d; q.append(i - 1)
        if c < C - 1 and dist[i + 1] < 0 and grid[i + 1] != WALL: dist[i + 1] = d; q.append(i + 1)
    print(dist[q[-1]])  # BFS order: the last cell dequeued is the farthest (S cells give 0)
main()
