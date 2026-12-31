import sys
from collections import deque


def main():
    H, W = map(int, sys.stdin.readline().split())
    # 外側を2マス分の壁で囲んで、1列に並べる
    WIDTH = W + 4
    open_ = [False] * (WIDTH * 2)
    inside = [False] * (WIDTH * 2)
    for _ in range(H):
        row = sys.stdin.readline().strip()
        open_ += [False, False] + [c == "." for c in row] + [False, False]
        inside += [False, False] + [True] * W + [False, False]
    open_ += [False] * (WIDTH * 2)
    inside += [False] * (WIDTH * 2)

    punch = [a * WIDTH + b for a in range(-2, 3) for b in range(-2, 3)
             if abs(a) + abs(b) < 4 and (a, b) != (0, 0)]
    INF = 10**9
    dist = [INF if x else -1 for x in inside]  # 外側には行かない
    start = 2 * WIDTH + 2
    goal = (H + 1) * WIDTH + W + 1
    dist[start] = 0
    done = [False] * len(dist)
    queue = deque([start])
    while queue:
        v = queue.popleft()
        if done[v]:
            continue
        done[v] = True
        d = dist[v]
        if v == goal:
            print(d)
            return
        for to in (v - 1, v + 1, v - WIDTH, v + WIDTH):
            if open_[to] and dist[to] > d:
                dist[to] = d
                queue.appendleft(to)
        for step in punch:
            if dist[v + step] > d + 1:
                dist[v + step] = d + 1
                queue.append(v + step)


main()
