# ABC297 Ex - Diff Adjacent

[問題ページ](https://atcoder.jp/contests/abc297/tasks/abc297_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ数の続きを、符号で打ち消す**

## 問題の要約

隣同士が全部違う正の整数の列のうち、合計が N のもの全部について、列の長さの合計を求めてください（998244353 で割った余り）。

- N ≤ 2×10^5

## 考え方

### 隣が同じものを打ち消す

隣が同じ列を除くために、次の工夫をします。「同じ数 k を j 個続けたかたまり」に、`(−1)^(j−1)` という重みを付け、かたまりを自由に並べます。

すると、同じ数が続く列は、かたまりの分け方が何通りもあり、重みを足すと**ちょうど 0** になります。隣が全部違う列だけが 1 で残ります。

### 多項式で表す

1つのかたまりを表す多項式は、

```
S(x) = Σ_k Σ_{j ≥ 1} (−1)^(j−1) x^(k j)
```

で、かたまりを何個でも並べたものは `1 ÷ (1 − S)` です。

### 長さの合計

長さを数えるために、1個ごとに y を掛けておき、y で微分して y = 1 とします。すると、

```
答え = [x^N]  D(x) ÷ (1 − S(x))²
D(x) = Σ_k Σ_{j ≥ 1} (−1)^(j−1) j x^(k j)
```

S と D の係数は、倍数を順に足すだけなので `N log N` で求まります。後は、べき級数の逆数と掛け算をするだけです。

## 小さい例で確認

入力
```text
4
```

出力
```text
8
```

(4), (1,3), (3,1), (1,2,1) で 1 + 2 + 2 + 3 です。

## コード

```python
import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << max(1, (n - 1).bit_length())
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


N = int(input())
S = np.zeros(N + 1, dtype=np.int64)
D = np.zeros(N + 1, dtype=np.int64)
for j in range(1, N + 1):  # j 個続けたかたまり
    sign = 1 if j % 2 == 1 else -1
    S[j::j] += sign
    D[j::j] += sign * j
Q = -S % MOD
Q[0] = 1
g = np.array([1], dtype=np.int64)  # 1 ÷ Q
while len(g) <= N:
    m = min(2 * len(g), N + 1)
    h = -convolve(Q[:m], g)[:m] % MOD
    h[0] = (h[0] + 2) % MOD
    g = convolve(g, h)[:m]
g = convolve(g, g)[:N + 1]
print(int((g[::-1] * (D % MOD) % MOD).sum() % MOD))
```

計算量：O(N log N)

## 間違えやすいところ

- 求めるのは列の個数ではなく、長さの合計です。

## 覚えておきたいこと

「隣が同じでない」は、**同じものの続きに −1 を掛けて打ち消す**。長さの合計は微分で求まる。
