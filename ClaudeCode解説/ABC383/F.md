# ABC383 F - Diversity

[問題ページ](https://atcoder.jp/contests/abc383/tasks/abc383_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：色ごとにまとめて、最初の1個だけボーナス**

## 問題の要約

N 個の商品（値段 P、価値 U、色 C）から、合計 X 円以下で選びます。`（価値の合計） + （色の種類の数） × K` を最大にしてください。

- N ≤ 500、X ≤ 50000

## 考え方

商品を**色ごとに並べて**おきます。同じ色の商品を続けて見れば、「この色を、もう買ったか」だけを覚えればよいです。

- `before[x]` = 前の色までで、x 円以下のときの最大
- `now[x]` = 今の色を1個以上買ったときの、x 円以下での最大

今の色の商品 (P, U) を見るとき、

```
now[x] = max( now[x], now[x − P] + U, before[x − P] + U + K )
```

色が終わったら、`before = max(before, now)` とします（買わない場合も含める）。

500 × 50000 = 2500万回なので、numpy を使います。

## 小さい例で確認

入力
```text
3 10 5
1 9 1
3 3 2
5 3 1
```

出力
```text
25
```

3つ全部買うと 9 円で、9+3+3 + 2×5 = 25 です。

## コード

```python
import sys
import numpy as np

N, X, K = map(int, input().split())
items = []
for _ in range(N):
    p, u, c = map(int, input().split())
    items.append((c, p, u))
items.sort()
before = np.zeros(X + 1, dtype=np.int64)
now = before
color = 0
for c, p, u in items:
    if c != color:
        before = np.maximum(before, now)
        now = np.full(X + 1, -10**18, dtype=np.int64)
        color = c
    best = np.maximum(now[:X + 1 - p], before[:X + 1 - p] + K) + u
    now[p:] = np.maximum(now[p:], best)
print(max(before.max(), now.max()))
```

計算量：O(NX)

## 間違えやすいところ

- 色ごとに並べないと、「どの色を買ったか」を全部覚えることになります。

## 覚えておきたいこと

種類ごとのボーナスは、**種類ごとに並べて、「買ったか」の2つの状態**で処理する。
