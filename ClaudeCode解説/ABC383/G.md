# ABC383 G - Bar Cover

[問題ページ](https://atcoder.jp/contests/abc383/tasks/abc383_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：半分に分けて、凸な列を合わせる**

## 問題の要約

1列に並んだ N 個のマスに整数が書いてあります。連続する K マスをおおうタイルを、重ならないように i 枚置いたときの、おおわれた数の合計の最大を、`i = 1, …, N ÷ K` の全部について求めてください。

- N ≤ 2×10^5、K ≤ 5

## 考え方

### 増え方は、だんだん小さくなる

`f(i)` = i 枚置いたときの最大、とすると、1枚増やしたときの増え方 `f(i+1) − f(i)` は、だんだん小さくなる（**凸**）ことが知られています。区間を選ぶ問題は、最小費用流という形で書けるからです。

凸な2つの列 f, g について、`h(i) = max_j (f(j) + g(i − j))` を求めるのは簡単です。**増え方を全部集めて、大きい順に並べる**だけです。

### 半分に分ける

列を左右の半分に分け、それぞれの答えを合わせます。真ん中をまたぐタイルがあるかもしれないので、

`F[a][b]` = 区間の左から a マス、右から b マスを使わないときの、増え方の列（a, b は 0〜K−1）

を求めておきます。またぐタイルが左に c マス、右に K − c マス出ているとき、

```
左の F[a][c] と 右の F[K − c][b] を合わせ、1枚と、そのタイルの値を加える
```

c = 0（またがない）と、c = 1〜K−1 の中の、最大を取ります。

### numpy でまとめて

長さ 100 くらいの、同じ長さの区間に分けて、普通の DP で F を求めます。その後、隣同士を合わせていくと、どの段でも全部の区間の長さが同じなので、まとめて計算できます。長さをそろえるために足すマスは、とても小さい値にしておきます。

## 小さい例で確認

入力
```text
6 3
-5 3 4 -1 6 -2
```

出力
```text
9 5
```

1枚なら 4 − 1 + 6 = 9、2枚なら全部で 5 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, K = int(data[0]), int(data[1])
m = 0
while N >> m > 100:
    m += 1
blocks = 1 << m
s = -(-N // blocks)  # 1 つの区間の長さ
A = np.full(blocks * s, -10**15, dtype=np.int64)
A[:N] = data[2:]
total = np.concatenate((np.zeros(1, dtype=np.int64), np.cumsum(np.maximum(A, -10**15))))
W = total[K:] - total[:-K]  # W[i] = マス i から始まるタイルの値
R = range(K) if m > 0 else range(1)

# F[a][b] は 2 次元の配列。行が区間、列が「何枚目での増え方」
F = [[None] * K for _ in range(K)]
start = np.arange(blocks) * s
for a in R:
    NONE = -(4 * 10**18)
    top = s // K
    dp = [np.full((blocks, top + 1), NONE, dtype=np.int64) for _ in range(s + 1)]
    for j in range(a, s + 1):
        if j > a:
            dp[j] = dp[j - 1].copy()
        dp[j][:, 0] = 0
        if j - K >= a:
            n = (j - K - a) // K + 1  # 前の列で使える個数
            value = dp[j - K][:, :n] + W[start + j - K][:, None]
            dp[j][:, 1:n + 1] = np.maximum(dp[j][:, 1:n + 1], value)
    for b in R:
        n = (s - a - b) // K
        F[a][b] = np.diff(dp[s - b][:, :n + 1], axis=1)

while blocks > 1:
    blocks //= 2
    middle = (2 * np.arange(blocks) + 1) * s  # 左右の境目
    R = range(K) if blocks > 1 else range(1)
    new = [[None] * K for _ in range(K)]
    for a in R:
        for b in R:
            n = (2 * s - a - b) // K
            best = np.full((blocks, n + 1), -(4 * 10**18), dtype=np.int64)
            for c in range(K):
                left, right = F[a][c][0::2], F[(K - c) % K][b][1::2]
                both = np.concatenate((left, right), axis=1)
                both = np.sort(-both, axis=1, kind="stable")
                value = np.zeros((blocks, both.shape[1] + 1), dtype=np.int64)
                np.cumsum(-both, axis=1, out=value[:, 1:])
                shift = 0
                if c > 0:
                    value += W[middle - c][:, None]
                    shift = 1
                part = best[:, shift:shift + value.shape[1]]
                np.maximum(part, value, out=part)
            new[a][b] = np.diff(best, axis=1)
    F = new
    s *= 2
print(*np.cumsum(F[0][0][0])[:N // K].tolist())
```

計算量：O(K² N log N)（K³ × N/K が1段分）

## 間違えやすいところ

- 大きい値のタイルから順に置くだけでは、間のすき間がむだになって、正しくなりません。

## 覚えておきたいこと

「i 個選ぶ最大」が凸なら、**半分に分けて、増え方の列を合わせて並べる**だけでよい。
