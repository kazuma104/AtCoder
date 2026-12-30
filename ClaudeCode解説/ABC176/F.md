# ABC176 F - Brave CHAIN

[問題ページ](https://atcoder.jp/contests/abc176/tasks/abc176_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：変わる所だけ更新するDP**

## 問題の要約

3N 枚のカードが並んでいます。左の5枚を並べ替えて、左の3枚を取り除くことを N−1 回行います。3枚が同じ数なら1点です。最後の3枚も同じなら1点です。得点の最大値を求めてください。

- N ≤ 2000

## 考え方

### 状態

毎回、5枚から3枚を取り除くので、**2枚**が残ります。`dp[a][b]` を「残りが a と b のときの最大の得点」とします（順番は関係ないので、`dp[a][b] = dp[b][a]`）。

### 次の3枚 x, y, z を加えたとき

- **x = y = z** なら、その3枚を取り除いて必ず1点。残りはそのまま。全体に +1 するだけなので、別の変数で覚えます
- そうでないとき、残す2枚の選び方は
  - (a, b) を残す → 変わらない
  - (a, x) を残す（x は新しい3枚のどれか。残りを y, z とする）→ b, y, z を取り除く。b = y = z なら1点
  - (x, y) を残す → a, b, z を取り除く。a = b = z なら1点

### 速く計算する

`best[a]` =「片方が a のときの最大」と、`whole` =「全体の最大」を持っておきます。すると、更新が必要なのは、x, y, z に関係する列だけになり、1回が O(N) で済みます。numpy でまとめて計算します。

## 小さい例で確認

入力
```text
2
1 2 1 2 2 1
```

出力
```text
2
```

最初の5枚から 2,2,2 を取り除き、残りの 1,1 と最後の 1 で2点です。

## コード

```python
import numpy as np

N = int(input())
A = [int(a) - 1 for a in input().split()]
MINUS = -10**6

dp = np.full((N, N), MINUS, dtype=np.int64)
dp[A[0], A[1]] = dp[A[1], A[0]] = 0
best = dp.max(axis=1)  # 片方が a のときの最大
bonus = 0  # 全体に足す得点

for i in range(2, 3 * N - 1, 3):
    x, y, z = A[i:i + 3]
    if x == y == z:
        bonus += 1
        continue
    whole = int(best.max())
    updates = []
    for keep, p, q in ((x, y, z), (y, z, x), (z, x, y)):
        # (a, keep) を残し、b と p と q を取り除く
        column = best.copy()
        if p == q:
            column = np.maximum(column, dp[:, p] + 1)
        updates.append((keep, column))
    # 新しい3枚のうち2枚 (p, q) を残し、a と b と r を取り除く
    pairs = [(p, q, max(whole, int(dp[r, r]) + 1)) for p, q, r in ((x, y, z), (y, z, x), (z, x, y))]

    for keep, column in updates:
        dp[:, keep] = np.maximum(dp[:, keep], column)
        dp[keep, :] = np.maximum(dp[keep, :], column)
        best = np.maximum(best, dp[:, keep])
        best[keep] = max(best[keep], dp[keep].max())
    for p, q, score in pairs:
        dp[p, q] = dp[q, p] = max(dp[p, q], score)
        best[p] = max(best[p], score)
        best[q] = max(best[q], score)

last = A[-1]
print(bonus + max(int(best.max()), int(dp[last, last]) + 1))
```

計算量：O(N²)

## 間違えやすいところ

- 更新する値は、`dp` を書き換える**前に**全部計算しておきます。

## 覚えておきたいこと

状態が多くても、**変わる所だけ更新**すれば速くなる。
