# ABC283 Ex - Popcount Sum

[問題ページ](https://atcoder.jp/contests/abc283/tasks/abc283_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1の個数を、割り算の和に直す**

## 問題の要約

1〜N の整数で、M で割った余りが R になるもの全部について、2進法で表したときの 1 の個数の合計を求めてください。T 個の場合に答えてください。

- T ≤ 10^5、N ≤ 10^9

## 考え方

### 1 の個数の公式

x の2進法での 1 の個数は、

```
x − ⌊x/2⌋ − ⌊x/4⌋ − ⌊x/8⌋ − …
```

です（例：x = 6 なら、6 − 3 − 1 = 2）。

### 足し合わせる

x は `R, R + M, R + 2M, …` の n 個です。だから、必要なのは、

```
Σ_{i=0}^{n−1} ⌊(M i + R) ÷ 2^k⌋
```

を、k = 0, 1, …, 29 について求めることです。これは **floor sum** と呼ばれる有名な和で、直線の下にある格子点を数えることと同じです。縦と横を入れかえながら数を小さくしていくと、ユークリッドの互除法のように、約30回で計算できます。

T が大きいので、T 個の場合を numpy で**同時に**計算します。

## 小さい例で確認

入力
```text
2
12 5 1
6 1 0
```

出力
```text
6
9
```

1つ目は 1（1個）、6（2個）、11（3個）です。

## コード

```python
import sys
import numpy as np


def floor_sum(n, m, a, b):  # Σ_{i=0}^{n-1} (a*i + b) // m を、配列のまま計算
    total = np.zeros(len(n), dtype=np.int64)
    alive = np.arange(len(n))
    while len(alive):
        part = n * (n - 1) // 2 * (a // m) + n * (b // m)
        a, b = a % m, b % m
        y = a * n + b
        total[alive] += part
        go = y >= m  # まだ残りがあるもの
        alive, y, m, a = alive[go], y[go], m[go], a[go]
        n, b, m, a = y // m, y % m, a, m
    return total


data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M, R = data[1:].reshape(-1, 3).T
n = np.where(N >= R, (N - R) // M + 1, 0)
ans = n * R + n * (n - 1) // 2 * M  # k = 0 のとき
for k in range(1, 30):
    ans -= floor_sum(n, np.full(len(n), 1 << k), M, R)
print("\n".join(map(str, ans.tolist())))
```

計算量：O(T log² N)

## 間違えやすいところ

- R = 0 のとき x = 0 も入りますが、1 の個数は 0 なので答えは変わりません。
- R が N より大きいことがあります。そのときは 0 です。

## 覚えておきたいこと

「等差数列を割った商の合計」は**floor sum**。1 の個数は、割り算の和に直せる。
