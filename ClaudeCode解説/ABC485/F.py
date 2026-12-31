import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M = data[0], data[1]
    goods = sorted(zip(data[2::2], data[3::2]), reverse=True)
    MINUS = -(1 << 60)
    F = np.full((N + 1, M + 1), MINUS, dtype=np.int64)
    F[0] = 0
    free = sum(v for c, v in goods)
    ans = [0] * (M + 1)
    now = M  # F は j = now のときのもの
    for n, (c, v) in enumerate(goods + [(0, 0)]):  # 料金がある商品は n 個
        # j = now, now-1, ..., c+1 に答える（c は次の商品の料金。最後だけ 0 まで）
        last = c + 1 if n < N else 0
        count = now - last + 1
        if count > 0:
            best = np.zeros(count, dtype=np.int64)
            for k in range(1, n + 1):
                row = F[k, M::-k][:count]
                np.maximum(best[:len(row)], row, out=best[:len(row)])
            for d in range(count):
                ans[now - d] = free + int(best[d])
        if n == N:
            break
        d = now - c
        if d:
            for k in range(1, n + 1):
                z = min(k * d, M + 1)
                F[k, z:] = F[k, :M + 1 - z].copy()
                F[k, :z] = MINUS
        for k in range(n, -1, -1):
            np.maximum(F[k + 1], F[k] + v, out=F[k + 1])
        free -= v
        now = c
        # j = c では、この商品の料金は 0 なので、次の答えでも正しい
    print("\n".join(map(str, ans)))


main()
