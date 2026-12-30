import numpy as np


def signs(values, goal):  # 合計が goal になる符号の列（なければ None）
    half = len(values) // 2
    left, right = values[:half], values[half:]

    def sums(v):  # ビットが 1 ならプラス
        s = np.array([-sum(v)], dtype=np.int64)
        for x in v:
            s = np.concatenate([s, s + 2 * x])
        return s

    a, b = sums(left), sums(right)
    order = np.argsort(a)
    a_sorted = a[order]
    need = goal - b
    place = np.minimum(np.searchsorted(a_sorted, need), len(a) - 1)
    hit = np.flatnonzero(a_sorted[place] == need)
    if len(hit) == 0:
        return None
    t = int(hit[0])
    s = int(order[place[t]])
    result = [s >> i & 1 for i in range(len(left))]
    return result + [t >> i & 1 for i in range(len(right))]


N, X, Y = map(int, input().split())
A = list(map(int, input().split()))
vertical = signs(A[0::2], Y)
horizontal = signs(A[1::2], X)
if vertical is None or horizontal is None:
    print("No")
else:
    # 向き：0 = 右, 1 = 上, 2 = 左, 3 = 下
    now = 0
    ans = ""
    for i in range(N):
        if i % 2 == 0:
            following = 1 if vertical[i // 2] else 3
        else:
            following = 0 if horizontal[i // 2] else 2
        ans += "L" if (following - now) % 4 == 1 else "R"
        now = following
    print("Yes")
    print(ans)
