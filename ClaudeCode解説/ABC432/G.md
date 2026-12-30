# ABC432 G - Sum of Binom(A, B)

[問題ページ](https://atcoder.jp/contests/abc432/tasks/abc432_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二項係数を階乗に分けて、たたみ込みにする**

## 問題の要約

A の数と B の数の全部の組について、二項係数 `C(A_i, B_j)` を足して、998244353 で割った余りを求めてください。

- N, M, 値 ≤ 5×10^5

## 考え方

値が a の A の個数を p[a]、値が b の B の個数を q[b] とします。

```
Σ_{a, b} p[a] q[b] × a! ÷ (b! (a − b)!)
 = Σ_b (q[b] ÷ b!) × Σ_a (p[a] a!) × (1 ÷ (a − b)!)
```

内側の和は、「`p[a] a!` の列」と「`1 ÷ k!` の列」を、`a − k = b` となるように掛けて足したものです。`1 ÷ k!` の列を逆に並べれば、普通の**たたみ込み**になり、FFT で全部の b についてまとめて求まります。

余りの数は大きいので、15 ビットずつ上と下に分けて FFT をします。

## 小さい例で確認

入力
```text
2 2
3 2
1 2
```

出力
```text
9
```

C(3,1) + C(3,2) + C(2,1) + C(2,2) = 3 + 3 + 2 + 1 です。

## コード

```python
import sys
import numpy as np

MOD = 998244353


def convolve(f, g):
    size = 1 << (len(f) + len(g) - 2).bit_length()
    rfft, irfft = np.fft.rfft, np.fft.irfft
    f1, f2 = rfft(f >> 15, size), rfft(f & 32767, size)
    g1, g2 = rfft(g >> 15, size), rfft(g & 32767, size)
    high = np.rint(irfft(f1 * g1, size)).astype(np.int64) % MOD
    mid = np.rint(irfft(f1 * g2 + f2 * g1, size)).astype(np.int64) % MOD
    low = np.rint(irfft(f2 * g2, size)).astype(np.int64) % MOD
    return ((high * (1 << 15) + mid) % MOD * (1 << 15) + low) % MOD


data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = int(data[0]), int(data[1])
V = int(data[2:].max())
p = np.bincount(data[2:2 + N], minlength=V + 1)
q = np.bincount(data[2 + N:], minlength=V + 1)
fact = [1] * (V + 1)
for i in range(1, V + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (V + 1)
inv[V] = pow(fact[V], -1, MOD)
for i in range(V, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
fact = np.array(fact, dtype=np.int64)
inv = np.array(inv, dtype=np.int64)
inner = convolve(p * fact % MOD, inv[::-1])[V:2 * V + 1]
print(int((q * inv % MOD * inner % MOD).sum() % MOD))
```

計算量：O(V log V)

## 間違えやすいところ

- 掛けて足す添え字の「差」が決まっているときは、片方を逆に並べます。

## 覚えておきたいこと

`C(a, b)` の合計は、**階乗に分けて**、a だけ、b だけ、a − b だけの部分にすると、たたみ込みになる。
