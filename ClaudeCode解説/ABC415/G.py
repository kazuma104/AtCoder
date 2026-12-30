import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    pairs = sorted(set(zip(data[2::2], data[3::2])))
    ans = N
    # 一番得な交換（B / D が最大。掛け算でくらべる）
    a, b = pairs[0]
    for c, d in pairs:
        if d * (a - b) > b * (c - d):
            a, b = c, d
    LIMIT = 10**5
    n = N
    if n > LIMIT:
        k = (n - LIMIT) // (a - b)
        ans += k * b
        n -= k * (a - b)
    # gain[D] = 今使える交換のうち、D 本減るものの B の最大
    LOW = -(1 << 50)
    gain = np.full(300, LOW, dtype=np.int64)
    f = np.zeros(n + 300, dtype=np.int64)  # n 本のときの値を f[n + 299] に入れる
    p = 0
    for m in range(1, n + 1):
        while p < len(pairs) and pairs[p][0] <= m:
            c, d = pairs[p]
            gain[299 - (c - d)] = max(int(gain[299 - (c - d)]), d)
            p += 1
        # f の m-299 〜 m 番目が、gain の 0 〜 299 番目と対応する
        f[m + 299] = max(0, int((f[m:m + 300] + gain).max()))
    print(ans + int(f[n + 299]))


main()
