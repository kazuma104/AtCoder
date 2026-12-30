import numpy as np


def main():
    N = int(input())
    P = [tuple(map(int, input().split())) for _ in range(N)]

    def on_line(a, d, p):
        v = [p[k] - a[k] for k in range(3)]
        return v[0] * d[1] == v[1] * d[0] and v[0] * d[2] == v[2] * d[0] and v[1] * d[2] == v[2] * d[1]

    lines = {}
    for i in range(N):
        for j in range(i):
            if P[i][0] != P[j][0]:
                d = [P[i][k] - P[j][k] for k in range(3)]
                members = tuple(k for k in range(N) if on_line(P[j], d, P[k]))
                lines[members] = (P[j], d)
    if not lines:
        print(N)
        return
    A = np.array([a for a, d in lines.values()], dtype=np.int64)
    D = np.array([d for a, d in lines.values()], dtype=np.int64)
    hidden = np.array([len(m) - 1 for m in lines], dtype=np.int64)
    best = int(hidden.max())
    for i in range(len(A)):
        c = np.cross(D[i], D)
        gap = A - A[i]
        ok = c.any(axis=1) & ((gap * c).sum(axis=1) == 0)
        c = c[ok]
        num = (np.cross(gap[ok], D[ok]) * c).sum(axis=1)
        den = (c * c).sum(axis=1)
        behind = A[i, 0] * den + num * D[i, 0] < 0  # 交点の x がマイナス
        g = np.gcd(num, den)
        total = {}
        keys = zip((num // g)[behind].tolist(), (den // g)[behind].tolist())
        for key, h in zip(keys, hidden[ok][behind].tolist()):
            total[key] = total.get(key, 0) + h
        if total:
            best = max(best, int(hidden[i]) + max(total.values()))
    print(N - best)


main()
