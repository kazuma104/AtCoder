# ABC387 G - Prime Circuit

[問題ページ](https://atcoder.jp/contests/abc387/tasks/abc387_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：奇数の素数の長さの輪が、頂点を共有しない**

## 問題の要約

N 頂点のつながった単純なグラフ（頂点に番号付き）で、「どの回路（同じ辺を2度通らずに元にもどる道）も、辺の数が素数」となるものは何個ですか（998244353 で割った余り）。

- N ≤ 2.5×10^5

## 考え方

### グラフの形

輪の長さは 3 以上なので、素数なら奇数です。

- 2つの輪が頂点を共有すると、つなげて長さ `p + q`（偶数）の回路ができて、だめ
- 2つの輪が辺を共有すると、できる3つの輪の長さが全部奇数になることはないので、だめ

だから、**輪は頂点を共有しない**グラフです。輪を1つのかたまりと考えると、全体は、かたまり（1頂点、または長さ p の輪）を、木の形につないだものになります。

### 数える

大きさ `s_1, …, s_k` のかたまりを木の形につなぐ方法は、`N^{k−2} × s_1 × … × s_k` 通りです（ケイリーの公式を広げたもの）。

長さ p の輪の作り方は `(p − 1)! / 2` 通りです。かたまり1つの母関数は、

```
C(x) = x + Σ_{p は奇数の素数} p × (p−1)!/2 ÷ p! × x^p = x + Σ x^p / 2
```

で、答えは、

```
N! ÷ N² × [x^N] exp( N × C(x) )
```

です。

### exp の計算

`F = exp(G)` は、**ニュートン法**で、項の数を2倍ずつ増やしながら求めます。

```
F ← F × (1 − log F + G),    log F = ∫ F' / F
```

掛け算は numpy の FFT で行います。

## 小さい例で確認

入力
```text
3
```

出力
```text
4
```

木が 3 個、三角形が 1 個です。

## コード

```python
import numpy as np

MOD = 998244353


def convolve(f, g, limit):  # 15 ビットずつに分けて FFT で掛ける
    n = min(len(f) + len(g) - 1, limit)
    size = 1 << (len(f) + len(g)).bit_length()
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


def inverse(f):  # 1 / f
    g = np.array([pow(int(f[0]), -1, MOD)], dtype=np.int64)
    while len(g) < len(f):
        n = min(2 * len(g), len(f))
        h = -convolve(f[:n], g, n) % MOD
        h[0] += 2
        g = convolve(g, h, n)
    return g


N = int(input())
fact = 1
inv = [0, 1]
for i in range(2, N + 1):
    fact = fact * i % MOD
    inv.append(-(MOD // i) * inv[MOD % i] % MOD)
inv = np.array(inv, dtype=np.int64)  # inv[i] = 1 / i
prime = np.ones(N + 1, dtype=bool)
prime[:2] = False
for p in range(2, int(N**0.5) + 1):
    if prime[p]:
        prime[p * p::p] = False
prime[2:3] = False
G = np.zeros(N + 1, dtype=np.int64)
G[prime] = N * pow(2, -1, MOD) % MOD
G[1] = N

F = np.array([1], dtype=np.int64)
while len(F) < N + 1:
    n = min(2 * len(F), N + 1)
    f = np.zeros(n, dtype=np.int64)
    f[:len(F)] = F
    slope = f[1:] * np.arange(1, n) % MOD  # F'
    log = np.zeros(n, dtype=np.int64)
    log[1:] = convolve(slope, inverse(f), n - 1) * inv[1:n] % MOD
    h = (G[:n] - log) % MOD
    h[0] += 1
    F = convolve(F, h, n)
print(int(F[N]) * fact % MOD * pow(N * N, -1, MOD) % MOD)
```

計算量：O(N log N)

## 間違えやすいところ

- 2 も素数ですが、単純なグラフに長さ 2 の輪はありません。

## 覚えておきたいこと

かたまりを木の形につなぐ方法は **`N^{k−2} Π s_i`**。全部のかたまりの組は exp で数える。
