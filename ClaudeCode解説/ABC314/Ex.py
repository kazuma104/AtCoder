import numpy as np


def main():
    N = int(input())
    data = np.array([list(map(int, input().split())) for _ in range(N)], dtype=float)
    ax, ay, bx, by = data.T
    dx, dy = bx - ax, by - ay
    length2 = dx * dx + dy * dy

    def farthest(x, y):  # x, y は同じ長さの列でもよい（縦に並べて計算する）
        px, py = x[:, None] - ax, y[:, None] - ay
        t = np.clip((px * dx + py * dy) / length2, 0, 1)
        return ((px - t * dx) ** 2 + (py - t * dy) ** 2).max(axis=1)

    def best_y(xs):  # それぞれの x について、y を動かした最小値
        low = np.zeros(len(xs))
        high = np.full(len(xs), 1000.0)
        for _ in range(55):
            m1 = (2 * low + high) / 3
            m2 = (low + 2 * high) / 3
            left = farthest(xs, m1) < farthest(xs, m2)
            high = np.where(left, m2, high)
            low = np.where(left, low, m1)
        return farthest(xs, low)

    low, high = 0.0, 1000.0
    for _ in range(12):  # 20 個の点で調べて、範囲を約 1/10 にする
        xs = np.linspace(low, high, 20)
        i = int(best_y(xs).argmin())
        low, high = xs[max(i - 1, 0)], xs[min(i + 1, 19)]
    print(f"{float(best_y(np.array([low]))[0]) ** 0.5:.15f}")


main()
