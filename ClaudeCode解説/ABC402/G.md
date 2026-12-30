# ABC402 G - Sum of Prod of Mod of Linear

[問題ページ](https://atcoder.jp/contests/abc402/tasks/abc402_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：積を2乗の和に直して、床関数の和で求める**

## 問題の要約

`Σ_{k=0}^{N−1} ((Ak + B_1) mod M) × ((Ak + B_2) mod M)` を求めてください（テストケースは 10^5 個以下）。

- N, M ≤ 10^6

## 考え方

### 積を2乗に直す

`x = (Ak + B_1) mod M`、`y = (Ak + B_2) mod M` とすると、`xy = (x² + y² − (x − y)²) ÷ 2` です。

B_1 ≤ B_2 とし、`d = B_2 − B_1` とすると、`y − x` は d か `d − M` のどちらかだけです。`d − M` になる回数 w は、`Σ ⌊(Ak + B_2)/M⌋ − Σ ⌊(Ak + B_1)/M⌋` です。だから、

```
Σ (x − y)² = w (M − d)² + (N − w) d²
```

### 余りの2乗の和

`x = Ak + B − M × ⌊(Ak + B)/M⌋` なので、2乗して足すと、次の3つが必要です。

```
F = Σ ⌊(Ak+B)/M⌋,   G = Σ k ⌊(Ak+B)/M⌋,   H = Σ ⌊(Ak+B)/M⌋²
```

これらは、**ユークリッドの互除法**と同じように、(A, M) を (M mod A, A) に小さくしながら計算できます（縦と横を入れかえて、格子点を数える）。

### まとめて計算

テストケースが多いので、numpy で全部まとめて進めます。F, G, H は、全部 64 ビットの整数に収まります。x² の和の途中の計算はあふれますが、最後の答えが 10^18 以下なので、2^64 で割った余りとして正しく求まります。

## 小さい例で確認

入力
```text
2
4 5 3 1 2
2 3 1 0 2
```

出力
```text
8
0
```

1つ目は 1×2 + 4×0 + 2×3 + 0×1 = 8、2つ目は 0×2 + 1×0 = 0 です。

## コード

```python
import sys
import numpy as np


def floor_sums(n, a, b, c):  # k = 0 〜 n についての F, G, H
    size = len(n)
    F, G, H = (np.zeros(size, dtype=np.int64) for _ in range(3))
    if size == 0:
        return F, G, H
    p, a = np.divmod(a, c)
    q, b = np.divmod(b, c)
    m = (a * n + b) // c
    go = np.flatnonzero(m > 0)  # m = 0 なら、全部 0
    if len(go):
        N, A, B, C, m = n[go], a[go], b[go], c[go], m[go]
        f, g, h = floor_sums(m - 1, C, C - B - 1, A)
        F[go] = x = N * m - f
        G[go] = (m * N * (N + 1) - h - f) // 2
        H[go] = N * m * (m + 1) - 2 * g - 2 * f - x
    s0 = n + 1
    s1 = n * (n + 1) // 2
    s2 = n * (n + 1) * (2 * n + 1) // 6
    H += p * p * s2 + q * q * s0 + 2 * p * q * s1 + 2 * q * F + 2 * p * G
    G += p * s2 + q * s1
    F += p * s1 + q * s0
    return F, G, H


data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M, A, B1, B2 = data[1:].reshape(-1, 5).T
B1, B2 = np.minimum(B1, B2), np.maximum(B1, B2)


def squares(B):  # Σ ((Ak + B) mod M)² と、F
    n = N - 1
    F, G, H = floor_sums(n, A, B, M)
    s1 = n * N // 2
    s2 = n * N * (2 * n + 1) // 6
    total = A * A * s2 + 2 * A * B * s1 + B * B * N
    total += M * M * H - 2 * M * (A * G + B * F)
    return total, F


x, F1 = squares(B1)
y, F2 = squares(B2)
w = F2 - F1
d = B2 - B1
ans = (x + y - w * (M - d) ** 2 - (N - w) * d * d) // 2
print("\n".join(map(str, ans.tolist())))
```

計算量：O(T log M)

## 間違えやすいところ

- N 個を全部足すと、`10^5 × 10^6` 回になります。

## 覚えておきたいこと

`(Ak + B) mod M` の和は、**床関数の和（互除法）**。積は2乗の和に直す。
