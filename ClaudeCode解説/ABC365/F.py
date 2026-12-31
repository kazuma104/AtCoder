import sys
import numpy as np


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N = int(data[0])
    a = data[1:1 + 2 * N:2].copy()
    b = data[2:2 + 2 * N:2].copy()
    s = np.zeros(N, dtype=np.int64)
    k = np.zeros(N, dtype=np.int64)
    sx, sy, tx, ty = data[2 + 2 * N:].reshape(-1, 4).T
    # 左から右へ進むようにそろえる
    swap = sx > tx
    sx, tx = np.where(swap, tx, sx), np.where(swap, sx, tx)
    sy, ty = np.where(swap, ty, sy), np.where(swap, sy, ty)
    rest = tx - sx  # あと通る列の数
    ans = rest.copy()
    x = sx.copy()  # 次に入る列（0 から数えて）
    y = sy.copy()
    step = 1
    while True:
        go = np.flatnonzero(rest & step)
        if len(go):
            v = x[go]
            old = y[go]
            new = np.clip(old, a[v], b[v])
            ans[go] += np.abs(old - new) + k[v]
            y[go] = new + s[v]
            x[go] += step
        step *= 2
        if step > N:
            break
        # 2 倍の長さの計算を作る
        half = step // 2
        n = len(a) - half
        c, d, t, m = a[half:], b[half:], s[half:], k[half:]
        a, b, s, k = a[:n], b[:n], s[:n], k[:n]
        low = np.clip(c, a, b)
        high = np.clip(d, a, b)
        q = low + s
        r = np.clip(q, c, d)
        a, b, s, k = low, high, r + t - low, k + np.abs(q - r) + m
    ans += np.abs(y - ty)
    print("\n".join(map(str, ans.tolist())))


main()
