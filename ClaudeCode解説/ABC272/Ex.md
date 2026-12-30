# ABC272 Ex - Flipping Coins 2

[問題ページ](https://atcoder.jp/contests/abc272/tasks/abc272_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：階段の形の盤にルークを置く数え方**

## 問題の要約

輪に並んだ N 枚のコインがあり、全部表です。A をランダムに並べ替え、i 回目に、場所 i から続く `A + 1` 枚を裏返します。最後に表のコインの枚数の期待値を求めてください（mod 998244353）。

- N ≤ 2×10^5

## 考え方

### 1枚だけを考える

どのコインも同じ立場です。1枚のコインについて、N 回の操作の「始まりの場所からコインまでの距離」は、0, 1, …, N−1 が**ちょうど1回ずつ**です。距離 d の操作に数 a が割り当てられると、`a ≥ d` のときに裏返されます。

表になる確率は `(1 + E) ÷ 2` です。E は「裏返された回数が偶数なら +1、奇数なら −1」の平均です。

### ルークの数え方

裏返されることを 1 + (−2) と考えると、

```
E × N! = Σ_k (−2)^k × r_k × (N − k)!
```

です。r_k は、「a ≥ d となる (a, d) の組を、重ならないように k 個選ぶ方法の数」です。a を小さい順に並べると、この組は**階段の形**になります。階段の形では、きれいな公式があります。b_i = (i 番目に小さい a) + 1 として（i = 0, 1, …）、

```
P(x) = Π_i (x + b_i − i) = Σ_k r_k × x(x−1)…(x−(N−k)+1)
```

### 求めたい値に直す

`x(x−1)…(x−m+1)` を `(−2)^(N−m) m!` に置きかえる計算が必要です。これは、x^n を `2 × (−2)^N × n! × [t^n] 1/(1 + e^t)` に置きかえるのと同じだと分かります（どちらも、(−1)^x を掛けて x = 0, 1, 2, … で足す計算になる）。

だから、

1. P(x) を普通の多項式として掛け算する（分割統治 + FFT）
2. `1/(1 + e^t)` を計算する（べき級数の逆数）
3. 係数を掛けて足す

で答えが求まります。

## 小さい例で確認

入力
```text
2
0 1
```

出力
```text
1
```

a = 0 の操作は1枚、a = 1 の操作は2枚を裏返すので、合計3回です。どちらの順番でも、2回裏返されたコインだけが表になり、1枚です。

## コード

```python
import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける（何行でも同時に）
    n = f.shape[-1] + g.shape[-1] - 1
    size = 1 << max(1, (n - 1).bit_length())
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[..., :n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[..., :n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[..., :n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


N = int(input())
A = sorted(map(int, input().split()))

# 1. P(x) = Π (x + b_i - i)
size = 1
while size < N:
    size *= 2
P = np.zeros((size, 2), dtype=np.int64)
P[:, 0] = 1  # 足りない所は 1 を掛ける
P[:N, 0] = [(a + 1 - i) % MOD for i, a in enumerate(A)]
P[:N, 1] = 1
while len(P) > 1:
    P = convolve(P[::2], P[1::2])
P = P[0][:N + 1]

fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (N + 1)
inv[N] = pow(fact[N], MOD - 2, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD

# 2. 1 ÷ (1 + e^t)
f = np.array(inv, dtype=np.int64)
f[0] = 2
half = (MOD + 1) // 2
g = np.array([half], dtype=np.int64)
while len(g) <= N:
    m = min(2 * len(g), N + 1)
    h = -convolve(f[:m], g)[:m] % MOD
    h[0] = (h[0] + 2) % MOD
    g = convolve(g, h)[:m]

# 3. 置きかえて足す
moment = np.array(fact, dtype=np.int64) * g % MOD
total = int((P * moment % MOD).sum() % MOD)
E = total * 2 * pow(-2, N, MOD) % MOD * inv[N] % MOD
print(N * (1 + E) % MOD * half % MOD)
```

計算量：O(N log² N)

## 間違えやすいところ

- 階段の公式は、**小さい順に並べた**ときに成り立ちます。

## 覚えておきたいこと

期待値は**1枚ずつ**考える。「重ならないように k 個選ぶ」はルークの配置の数え方。
