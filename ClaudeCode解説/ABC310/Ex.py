import numpy as np


def main():
    N, H = map(int, input().split())
    R = 600
    NEG = -4 * 10**18
    one = np.full(2 * R + 1, NEG, dtype=np.int64)  # one[s + R]
    for _ in range(N):
        c, d = map(int, input().split())
        # C を c 〜 300 のどれと考えてもよい
        one[c + R:301 + R] = np.maximum(one[c + R:301 + R], d)

    def combine(f, g):
        result = np.full(2 * R + 1, NEG, dtype=np.int64)
        for t in range(-R, R + 1):
            x = f[t + R]
            if x < 0:
                continue
            # s = t + u, |s| <= R, |u| <= R
            l, r = max(-R, -R - t), min(R, R - t)
            part = result[l + t + R:r + t + R + 1]
            np.maximum(part, g[l + R:r + R + 1] + x, out=part)
        result[result < 0] = NEG
        return np.minimum(result, H)

    powers = [one]
    while powers[-1][R] < H:
        powers.append(combine(powers[-1], powers[-1]))
    now = np.full(2 * R + 1, NEG, dtype=np.int64)  # 0 個の技
    now[R] = 0
    k = 0
    for j in range(len(powers) - 1, -1, -1):
        t = combine(now, powers[j])
        if t[R] < H:
            now = t
            k += 1 << j
    print(k + 1)


main()
