import numpy as np

N, K = map(int, input().split())
meats = [tuple(map(int, input().split())) for _ in range(N)]
P = np.array([complex(x, y) for x, y, c in meats])  # 点を複素数で表す
C = np.array([c for x, y, c in meats], dtype=float)

i, j = np.triu_indices(N, 1)  # 全部の組
between = P[j] - P[i]
length = np.abs(between)
direction = between / length  # i から j への向き


def possible(T):
    r = T / C
    # 2つの円の交点：i から direction の向きに a、横に ±b
    a = (length**2 + r[i]**2 - r[j]**2) / (2 * length)
    b2 = r[i]**2 - a**2
    ok = b2 >= 0  # 交わる組だけ
    foot = P[i][ok] + direction[ok] * a[ok]
    side = direction[ok] * 1j * np.sqrt(b2[ok])
    points = np.concatenate([P, foot + side, foot - side])
    seconds = np.abs(points[:, None] - P[None, :]) * C
    return bool(((seconds <= T + 1e-7).sum(axis=1) >= K).any())


low, high = 0.0, 300000.0
for _ in range(60):
    middle = (low + high) / 2
    if possible(middle):
        high = middle
    else:
        low = middle
print(high)
