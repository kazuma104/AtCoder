# ABC373 F - Knapsack with Diminishing Values

[問題ページ](https://atcoder.jp/contests/abc373/tasks/abc373_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ重さをまとめてから、ナップサック**

## 問題の要約

N 種類の品物（重さ w_i、価値 v_i）を、容量 W のバッグに入れます。種類 i を k 個入れると、うれしさは `k v_i − k²` です。うれしさの合計の最大を求めてください。

- N, W ≤ 3000

## 考え方

### 1個ずつの得

種類 i の k 個目を入れたときに増えるうれしさは、

```
( k v − k² ) − ( (k−1) v − (k−1)² ) = v − 2k + 1
```

で、`v − 1, v − 3, v − 5, …` と、だんだん小さくなります。

### 同じ重さをまとめる

重さが同じ品物は、どれを入れても重さの変わり方が同じです。だから、同じ重さ w の種類全部の中から、**得の大きい順に1個ずつ**選べばよいです（優先度付きキュー）。得がマイナスになったら、やめます。

これで、重さ w ごとに、「n 個入れたときの得の合計 `G[n]`」が分かります。n は `W ÷ w` 以下です。

### ナップサック

重さ w = 1〜W について、n 個入れる場合を全部試します。

```
new[c] = max_n ( dp[c − n w] + G[n] )
```

n の個数は、全部の w の合計で `W/1 + W/2 + … ≒ W log W` 通りです。それぞれを numpy でまとめて計算します。

## 小さい例で確認

入力
```text
2 10
3 4
3 2
```

出力
```text
5
```

1種類目を2個で 4、2種類目を1個で 1 です。

## コード

```python
import sys
from heapq import heapify, heapreplace
import numpy as np
input = sys.stdin.readline

N, W = map(int, input().split())
groups = [[] for _ in range(W + 1)]
for _ in range(N):
    w, v = map(int, input().split())
    groups[w].append(-(v - 1))  # 1 個目の得（大きい順に取り出すため、マイナスにする）
dp = np.zeros(W + 1, dtype=np.int64)
for w in range(1, W + 1):
    heap = groups[w]
    if not heap:
        continue
    heapify(heap)
    new = dp.copy()
    total = 0
    for n in range(1, W // w + 1):
        gain = -heap[0]
        if gain <= 0:
            break
        total += gain
        heapreplace(heap, -(gain - 2))
        np.maximum(new[n * w:], dp[:W + 1 - n * w] + total, out=new[n * w:])
    dp = new
print(dp.max())
```

計算量：O(W² log W)

## 間違えやすいところ

- 種類ごとに個数を全部試すと、同じ重さの種類が多いときに間に合いません。

## 覚えておきたいこと

得がだんだん減る品物は、**同じ重さでまとめて、大きい順に選ぶ**。
