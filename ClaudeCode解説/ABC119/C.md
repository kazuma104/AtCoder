# ABC119 C - Synthetic Kadomatsu

[問題ページ](https://atcoder.jp/contests/abc119/tasks/abc119_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：4進数の全探索**

## 問題の要約

N 本の竹から、長さ A, B, C の3本を作ります。1伸ばす・1縮めるのに1、2本をつなぐのに10のMPが必要です。最小のMPを求めてください。

- N ≤ 8

## 考え方

竹1本ごとに、「A に使う」「B に使う」「C に使う」「使わない」の4通りがあります。全部で 4^8 = 65536 通りなので、全部試せます。

分け方を決めると、費用は次のように計算できます。

- A 用が k 本なら、つなぐのに `(k−1) × 10`
- つないだ長さと A との差の分だけ伸び縮み：`|合計 − A|`

B と C も同じです。どれかが 0 本の分け方は使えません。

## 小さい例で確認

入力
```text
4 50 30 20
48
15
16
20
```

出力
```text
13
```

48→50 で 2、15+16 = 31→30 で 10+1、20 はそのまま。合計 13 です。

## コード

```python
from itertools import product

N, *target = map(int, input().split())
bamboo = [int(input()) for _ in range(N)]

best = float("inf")
for use in product(range(4), repeat=N):  # 0, 1, 2 = A, B, C 用、3 = 使わない
    length = [0] * 4
    count = [0] * 4
    for u, l in zip(use, bamboo):
        length[u] += l
        count[u] += 1
    if 0 in count[:3]:
        continue
    cost = sum(abs(length[i] - target[i]) + 10 * (count[i] - 1) for i in range(3))
    best = min(best, cost)
print(best)
```

計算量：O(4^N × N)

## 間違えやすいところ

- 「使わない」の選択肢を忘れないようにします。
- 伸ばしてからつないでも、つないでから伸ばしても、費用は同じです。

## 覚えておきたいこと

それぞれに選択肢が4つなら、**4^N 通り**を全部試す。
