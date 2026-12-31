# ABC385 G - Counting Buildings

[問題ページ](https://atcoder.jp/contests/abc385/tasks/abc385_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番高いビルで左右に分けて、スターリング数**

## 問題の要約

1〜N の順列をビルの高さとします。左から見えるビルの数を L、右から見えるビルの数を R とするとき、`L − R = K` となる順列は何個ですか（998244353 で割った余り）。

- N ≤ 2×10^5

## 考え方

一番高いビル N は、左からも右からも見えます。N の左側に、左から見えるビルが a 個、右側に、右から見えるビルが b 個あるとすると、`L − R = a − b` です。

### 輪に置きかえる

見えるビルごとに、「そのビルと、そのビルに隠された直後のビルたち」を1つのグループにします。1つのグループは、一番高いものが先頭の並びなので、**輪（円順列）**と同じ数だけあります。

N − 1 個のビルを m 個の輪に分ける方法は、**第1種スターリング数** `[N−1, m]` 通りです。そのうち a 個を左、残り `b = m − a` 個を右に置く方法が `C(m, a)` 通りです。置いたグループの順番は、高さの順に決まります。だから、答えは、

```
Σ_m [N−1, m] × C(m, a)    （a − b = K、a + b = m なので a = (m + K) ÷ 2）
```

### スターリング数を求める

`x (x+1) (x+2) … (x+N−2)` を展開した係数が、スターリング数です。`f_n(x)` = 先頭 n 個の積とすると、

```
f_{2n}(x) = f_n(x) × f_n(x + n)
```

なので、**倍々**に作れます。`f_n(x + n)` は、二項定理から、1回の畳み込み（FFT）で求まります。

## 小さい例で確認

入力
```text
3 -1
```

出力
```text
1
```

L = 1, R = 2 は (3, 1, 2) だけです。

## コード

```python
import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << (n - 1).bit_length() if n > 1 else 2
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


N, K = map(int, input().split())
fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (N + 1)
inv[N] = pow(fact[N], -1, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
F, I = np.array(fact, dtype=np.int64), np.array(inv, dtype=np.int64)

f = np.array([1], dtype=np.int64)  # f_0 = 1
n = 0
for bit in bin(N - 1)[2:]:
    if n > 0:
        # f(x + n) を求める
        power = [1] * (n + 1)
        for i in range(1, n + 1):
            power[i] = power[i - 1] * n % MOD
        a = f * F[:n + 1] % MOD
        b = np.array(power, dtype=np.int64) * I[:n + 1] % MOD
        g = convolve(a, b[::-1])[n:] * I[:n + 1] % MOD
        f = convolve(f, g)
        n *= 2
    if bit == "1":  # (x + n) を 1 つ掛ける
        new = np.zeros(n + 2, dtype=np.int64)
        new[1:] = f
        new[:-1] += f * n % MOD
        f = new % MOD
        n += 1
m = np.arange(N)
m = m[(m >= abs(K)) & ((m + K) % 2 == 0)]
a = (m + K) // 2
print(int((f[m] * F[m] % MOD * I[a] % MOD * I[m - a] % MOD).sum()) % MOD)
```

計算量：O(N log N)

## 間違えやすいところ

- 一番高いビルは両方から見えるので、差には関係しません。残りの N − 1 個で考えます。

## 覚えておきたいこと

「見えるビルの数」は、**第1種スターリング数**（輪に分ける方法の数）。
