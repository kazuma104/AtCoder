import numpy as np

N, M, K = map(int, input().split())
A = np.array(input().split(), dtype=np.int64)
R = K - int(A.sum())
if M == N:
    print(*[0] * N)
else:
    order = np.argsort(A, kind="stable")
    S = A[order]
    P = np.zeros(N + 1, dtype=np.int64)
    P[1:] = np.cumsum(S)
    place = np.empty(N, dtype=np.int64)
    place[order] = np.arange(N)
    inside = place >= N - M  # 上から M 人に入っている
    low = np.where(inside, N - M - 1, N - M)

    def sure(X):  # X 票入ったら確定するか（全員まとめて）
        t = A + X + 1
        p = np.searchsorted(S, t)  # t より少ない人の数
        n = np.maximum(p - low, 0)
        n -= inside & (n > 0)  # 自分を除く
        total = P[np.maximum(p, low)] - P[low]
        total -= np.where(inside & (p > low), A, 0)
        # n * t が大きくなりすぎないように、割り算でくらべる
        rest = R - X + total
        return (n > 0) & (rest // np.maximum(n, 1) < t)

    ng = np.full(N, -1, dtype=np.int64)
    ok = np.full(N, R + 1, dtype=np.int64)  # R + 1 はできない印
    while True:
        go = ok - ng > 1
        if not go.any():
            break
        mid = (ok + ng) // 2
        good = sure(mid)
        ok = np.where(go & good, mid, ok)
        ng = np.where(go & ~good, mid, ng)
    print(*np.where(ok > R, -1, ok).tolist())
