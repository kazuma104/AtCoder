# ABC352 G - Socks 3

[問題ページ](https://atcoder.jp/contests/abc352/tasks/abc352_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：まだ終わっていない確率を、回数ごとに足す**

## 問題の要約

色 i の靴下が A_i 枚あります。同じ色が2枚そろうまで、もどさずに1枚ずつ取り出します。取り出す回数の期待値を求めてください（mod 998244353）。

- N ≤ 3×10^5、A_i ≤ 3000

## 考え方

### 期待値の直し方

回数の期待値は、「k 回取り出しても、まだそろっていない確率」を k = 0, 1, 2, … について合計したものです。

### 確率

k 回でそろっていないのは、k 枚の色が全部違うときです。色の選び方と、その中の1枚の選び方は、

```
e_k = （ (1 + A_1 x)(1 + A_2 x) … (1 + A_N x) の x^k の係数 ）
```

通りです。順番も考えると `k! × e_k` 通りで、全体は `T × (T−1) × … × (T−k+1)` 通りです（T は全部の枚数）。

### 掛け算

A_i は 3000 種類以下なので、同じ A が c 個あれば、`(1 + A x)^c` を二項係数ですぐに作れます。あとは、次数の小さいものから順に、2つずつ FFT で掛けます。

## 小さい例で確認

入力
```text
2
2 2
```

出力
```text
665496238
```

2枚目でそろう確率は 1/3、3枚目なら必ずそろうので、2/3 + 2 = 8/3 です。

## コード

```python
from heapq import heapify, heappush, heappop
import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << (n - 1).bit_length()
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


def main():
    N = int(input())
    A = list(map(int, input().split()))
    T = sum(A)
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (N + 1)
    inv[N] = pow(fact[N], MOD - 2, MOD)
    for i in range(N, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    count = {}
    for a in A:
        count[a] = count.get(a, 0) + 1
    polys = []
    for number, (a, c) in enumerate(count.items()):
        f = []
        x = fact[c]
        for i in range(c + 1):  # C(c, i) a^i
            f.append(x * inv[i] % MOD * inv[c - i] % MOD)
            x = x * a % MOD
        polys.append((c, number, np.array(f, dtype=np.int64)))
    heapify(polys)
    number = len(polys)
    while len(polys) > 1:
        c, _, f = heappop(polys)
        d, _, g = heappop(polys)
        heappush(polys, (c + d, number, convolve(f, g)))
        number += 1
    e = polys[0][2].tolist()
    # 分母 T (T-1) … (T-k+1) の逆数を、後ろから順に作る
    bottom = 1
    for k in range(N):
        bottom = bottom * (T - k) % MOD
    x = pow(bottom, MOD - 2, MOD)
    ans = 0
    for k in range(N, -1, -1):
        ans += fact[k] * e[k] % MOD * x
        if k > 0:
            x = x * (T - k + 1) % MOD
    print(ans % MOD)


main()
```

計算量：O(N log² N)

## 間違えやすいところ

- k = 0 と k = 1 の確率はどちらも 1 で、これも足します。

## 覚えておきたいこと

「〜するまでの回数」の期待値は、**まだ終わっていない確率の合計**。
