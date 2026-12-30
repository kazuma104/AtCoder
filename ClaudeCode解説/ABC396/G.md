# ABC396 G - Flip Row or Col

[問題ページ](https://atcoder.jp/contests/abc396/tasks/abc396_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：列の反転を決めると、行は小さい方を選ぶだけ**

## 問題の要約

H×W の 0/1 のマスで、「1行を全部反転」「1列を全部反転」が何回でもできます。1 の個数の最小を求めてください。

- H ≤ 2×10^5、W ≤ 18

## 考え方

列の反転の仕方を x（W ビット）と決めると、行 r は `r XOR x` になります。行ごとに、反転するかどうかを選べるので、1 の個数は `min(1 の個数, W − 1 の個数)` になります。

```
f(x) = Σ_r cost(r XOR x),   cost(y) = min(popcount(y), W − popcount(y))
```

これを `2^18` 通りの x 全部で、そのまま計算すると間に合いません。

`count[r]` = 行 r の個数、とすると、

```
f(x) = Σ_r count[r] × cost[r XOR x]
```

で、これは **XOR の畳み込み**です。**アダマール変換**をすると、変換した後の掛け算だけで求まります。

1. count と cost を変換する（`(a, b) → (a + b, a − b)` を、ビットごとに行う）
2. 同じ場所同士を掛ける
3. もう一度変換して、`2^W` で割る

## 小さい例で確認

入力
```text
3 3
100
010
110
```

出力
```text
2
```

1行目と1列目を反転するなどで、2個になります。

## コード

```python
import sys
import numpy as np

H, W, *rows = sys.stdin.read().split()
W = int(W)
size = 1 << W
count = np.bincount([int(r, 2) for r in rows], minlength=size).astype(np.int64)
ones = np.zeros(1, dtype=np.int64)  # ones[y] = y の 1 のビットの個数
for _ in range(W):
    ones = np.concatenate((ones, ones + 1))
cost = np.minimum(ones, W - ones)


def transform(a):
    for b in range(W):
        a = a.reshape(-1, 2, 1 << b)
        a = np.stack((a[:, 0] + a[:, 1], a[:, 0] - a[:, 1]), axis=1)
    return a.ravel()


f = transform(transform(count) * transform(cost)) // size
print(f.min())
```

計算量：O(H + W × 2^W)

## 間違えやすいところ

- 途中の値は、`2×10^5 × 18 × 2^18 × 2^18` より小さく収まるかに注意します（実際には、64 ビットの整数に収まります）。

## 覚えておきたいこと

`Σ a[r] × b[r XOR x]` を全部の x で求めるのは、**アダマール変換**。
