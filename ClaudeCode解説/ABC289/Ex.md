# ABC289 Ex - Trio

[問題ページ](https://atcoder.jp/contests/abc289/tasks/abc289_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「会う」から「初めて会う」を割り算で求める**

## 問題の要約

3人が数直線の A, B, C にいて、毎時刻、左右のどちらかへ半分ずつの確率で1動きます。時刻 T に**初めて**3人が同じ場所にいる確率を求めてください（mod 998244353）。

- A, B, C, T ≤ 10^5、A, B, C の偶奇は同じ

## 考え方

### 会う場合の数

「時刻 t に3人が同じ場所にいる」動き方の数を `P[t]` とします（初めてでなくてもよい）。

場所を2で割って、一番左の人を 0 とし、3人の場所を a, b, c とします。右へ動いた回数を、同じ場所になるように `k − a, k − b, k − c` とすると、

```
P[t] = Σ_k C(t, k − a) × C(t, k − b) × C(t, k − c)
```

`C(t, k − a) = t! ÷ (k − a)! ÷ (t − k + a)!` なので、

- `F[k] = 1 ÷ ((k−a)! (k−b)! (k−c)!)`
- `G[m] = 1 ÷ ((m+a)! (m+b)! (m+c)!)`

とすれば、`P[t] = t!³ × Σ_{k + m = t} F[k] G[m]` と、畳み込み1回で全部求まります。

### 初めて会う

3人が同じ場所から始めて、t 後に同じ場所にいる動き方の数を `Q[t]` とします（a = b = c = 0 とした P）。

時刻 t に会っているなら、初めて会った時刻 s があり、その後 `t − s` でまた会っています。

```
P[t] = Σ_s 初めて[s] × Q[t − s]
```

つまり、多項式で `P = 初めて × Q` なので、`初めて = P ÷ Q` です。Q の逆数（べき級数の逆元）を求めて掛け、最後に `8^T` で割ります。

## 小さい例で確認

入力
```text
1 1 3 1
```

出力
```text
873463809
```

1, 1 の2人が右へ、3 の人が左へ動く 1/8 です。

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


A, B, C, T = map(int, input().split())
low = min(A, B, C)
places = [(x - low) // 2 for x in (A, B, C)]
size = T + max(places) + 1
fact = [1] * size
for i in range(1, size):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * size
inv[-1] = pow(fact[-1], MOD - 2, MOD)
for i in range(size - 1, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
fact = np.array(fact, dtype=np.int64)
inv = np.array(inv, dtype=np.int64)
cube = fact[:T + 1] * fact[:T + 1] % MOD * fact[:T + 1] % MOD


def meet(places):
    F = np.ones(T + 1, dtype=np.int64)
    G = np.ones(T + 1, dtype=np.int64)
    for a in places:
        part = np.zeros(T + 1, dtype=np.int64)
        if a <= T:
            part[a:] = inv[:T + 1 - a]
        F = F * part % MOD
        G = G * inv[a:a + T + 1] % MOD
    return convolve(F, G)[:T + 1] * cube % MOD


P = meet(places)
Q = meet([0, 0, 0])
# 1 ÷ Q（Q[0] = 1）
g = np.array([1], dtype=np.int64)
while len(g) <= T:
    m = min(2 * len(g), T + 1)
    h = -convolve(Q[:m], g)[:m] % MOD
    h[0] = (h[0] + 2) % MOD
    g = convolve(g, h)[:m]
total = int((P * g[::-1] % MOD).sum() % MOD)  # x^T の係数だけ求める
print(total * pow(pow(8, T, MOD), MOD - 2, MOD) % MOD)
```

計算量：O((T + 座標) log T)

## 間違えやすいところ

- 時刻 0 で最初から同じ場所なら、T = 0 の答えは 1、T > 0 の答えは 0 です。

## 覚えておきたいこと

「初めて〜する」確率は、**「〜する」の列を、「もどってくる」の列で割る**と求まる。
