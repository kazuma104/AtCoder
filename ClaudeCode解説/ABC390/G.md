# ABC390 G - Permutation Concatenation

[問題ページ](https://atcoder.jp/contests/abc390/tasks/abc390_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：後ろに並ぶ数の桁数を、母関数で数える**

## 問題の要約

1〜N の順列を、そのままつなげて読んだ整数を f(P) とします（例：1, 20, 34 → 12034）。全部の順列の f(P) を合計してください（998244353 で割った余り）。

- N ≤ 2×10^5

## 考え方

数 v が f(P) に足す値は、`v × 10^{（v より後ろの数の桁数の合計）}` です。

v の後ろに並ぶ数の集合を T（t 個）とすると、並べ方は `t! × (N − 1 − t)!` 通りです。だから、「t 個を選ぶ全部の方法についての、`10^{桁数の合計}` の合計」が分かればよいです。

k 桁の数が `c_k` 個あるとき、これは次の多項式の `x^t` の係数です。

```
Π_k (1 + 10^k x)^{c_k}    （v 自身は除く）
```

v の桁数を d とすると、v を除くのは、全体の積を `(1 + 10^d x)` で1回割ることです。d は 1〜6 しかないので、6 回割れば十分です。

- `(1 + 10^k x)^{c_k}` は、二項定理ですぐに求まる。掛け合わせるのは FFT で5回
- `(1 + a x)` で割るのは、前から順に `q_t = p_t − a × q_{t−1}`

桁数が d の数の合計と掛けて、足し合わせます。

## 小さい例で確認

入力
```text
3
```

出力
```text
1332
```

123 + 132 + 213 + 231 + 312 + 321 = 1332 です。

## コード

```python
import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << n.bit_length()
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


N = int(input())
fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (N + 1)
inv[N] = pow(fact[N], -1, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD

whole = np.array([1], dtype=np.int64)
groups = []  # (10^k, k 桁の数の合計)
k = 1
while 10 ** (k - 1) <= N:
    low, high = 10 ** (k - 1), min(N, 10**k - 1)
    c = high - low + 1
    base = 10**k % MOD
    poly = []
    p = 1
    for t in range(c + 1):
        poly.append(fact[c] * inv[t] % MOD * inv[c - t] % MOD * p % MOD)
        p = p * base % MOD
    whole = convolve(whole, np.array(poly, dtype=np.int64))
    groups.append((base, (low + high) * c // 2))
    k += 1
whole = whole.tolist()
ways = [fact[t] * fact[N - 1 - t] % MOD for t in range(N)]
ans = 0
for base, total in groups:
    q = 0
    s = 0
    for t in range(N):
        q = (whole[t] - base * q) % MOD
        s += q * ways[t]
    ans += s % MOD * total
print(ans % MOD)
```

計算量：O(N log N)

## 間違えやすいところ

- v 自身は、自分の後ろには並びません。割り算で除くのを忘れないようにします。

## 覚えておきたいこと

「いくつか選んで、値の積を合計」は、**(1 + a x) の積の係数**。1つ除くのは、割り算でできる。
