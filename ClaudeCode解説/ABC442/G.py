import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
C = int(data[1])
W, V, K = data[2::3], data[3::3], data[4::3]


def prepare(w):  # groups[r] = (先に r 個取ったときの価値, まとまりの価値, まとまりの個数)
    order = np.flatnonzero(W == w)
    order = order[np.argsort(-V[order], kind="stable")]
    v = V[order]
    k = np.minimum(K[order], C)
    count = np.concatenate(([0], np.cumsum(k)))  # 個数の累積和
    value = np.concatenate(([0], np.cumsum(k * v)))  # 価値の累積和
    v = np.concatenate((v, [0]))
    total = int(count[-1])

    def best(n):  # 価値の高い順に n 個取ったときの価値
        i = np.searchsorted(count, n, "right") - 1
        return value[i] + (n - count[i]) * v[i]

    g = 6 // w
    result = []
    for r in range(g):
        if r > total:
            result.append(None)
            continue
        # 1 つの種類の中にできるまとまり
        first = np.maximum(0, -((r - count[:-1]) // g))
        last = (count[1:] - r) // g
        inside = np.maximum(0, last - first)
        # 種類の境目をまたぐまとまり
        q = (count[1:-1] - r) // g
        q = np.unique(q[((count[1:-1] - r) % g != 0) & (count[1:-1] > r)])
        q = q[r + (q + 1) * g <= total]
        cross = best(r + (q + 1) * g) - best(r + q * g)
        gv = np.concatenate((v[:-1] * g, cross))
        gn = np.concatenate((inside, np.ones(len(q), dtype=np.int64)))
        keep = gn > 0
        gv, gn = gv[keep], gn[keep]
        s = np.argsort(-gv, kind="stable")
        result.append((int(best(np.int64(r))), gv[s], gn[s]))
    return result


G = [prepare(1), prepare(2), prepare(3)]
ans = 0
for r1, g1 in enumerate(G[0]):
    for r2, g2 in enumerate(G[1]):
        for r3, g3 in enumerate(G[2]):
            rest = C - r1 - 2 * r2 - 3 * r3
            if rest < 0 or g1 is None or g2 is None or g3 is None:
                continue
            n = rest // 6  # 取れるまとまりの個数
            gv = np.concatenate((g1[1], g2[1], g3[1]))
            gn = np.concatenate((g1[2], g2[2], g3[2]))
            s = np.argsort(-gv, kind="stable")
            gv, gn = gv[s], gn[s]
            count = np.cumsum(gn)
            i = int(np.searchsorted(count, n))
            total = g1[0] + g2[0] + g3[0] + int((gv[:i] * gn[:i]).sum())
            if i < len(gv):
                before = int(count[i - 1]) if i > 0 else 0
                total += (n - before) * int(gv[i])
            ans = max(ans, total)
print(ans)
