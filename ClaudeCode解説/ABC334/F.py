import sys
from collections import deque
from math import hypot


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K, sx, sy = data[:4]
    X = data[4::2]
    Y = data[5::2]
    home = [hypot(x - sx, y - sy) for x, y in zip(X, Y)]
    D = [0.0]
    for i in range(1, N):
        D.append(D[-1] + hypot(X[i] - X[i - 1], Y[i] - Y[i - 1]))
    # 子供を 0 から数える。dp = 子供 i-1 まで配り終わった最小の距離
    dp = 0.0
    window = deque()  # (j, g(j))。g は小さい順
    for i in range(N):
        g = dp + home[i] - D[i]
        while window and window[-1][1] >= g:
            window.pop()
        window.append((i, g))
        if window[0][0] <= i - K:
            window.popleft()
        dp = window[0][1] + D[i] + home[i]
    print(f"{dp:.15f}")


main()
