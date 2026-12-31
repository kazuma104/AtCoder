# ABC332 G - Not Too Many Balls

[問題ページ](https://atcoder.jp/contests/abc332/tasks/abc332_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最小カットは、番号の合計だけで決まる**

## 問題の要約

色 i のボールが A_i 個、箱 j には合計 B_j 個まで入ります。色 i のボールは、箱 j に `i × j` 個まで入れられます。入れられるボールの最大の個数を求めてください。

- N ≤ 500、M ≤ 5×10^5

## 考え方

「始点 → 色 i（容量 A_i） → 箱 j（容量 i × j） → 終点（容量 B_j）」というグラフの**最大流**です。辺が多すぎるので、同じ値になる**最小カット**を考えます。

### 色の側を決める

始点側に残す色の集合を S とします。カットの容量は、

- S に入れない色の `A_i` の合計
- 箱 j ごとに、「終点への辺 B_j」か「S の色からの辺 `j × （S の番号の合計）`」の小さい方

の合計です。2つ目は、S の**番号の合計 s** だけで決まります。

### 計算

1. `best[s]` = 番号の合計が s になるように色を選んだときの、A の合計の最大（ナップサック。s は 125250 以下）
2. `f(s) = Σ_j min(B_j, j × s)`。`s ≤ B_j ÷ j` なら `j × s`、それより大きければ `B_j` なので、`B_j ÷ j`（切り捨て）ごとにまとめておけば、累積和で全部の s について求まる
3. `（A の合計） − best[s] + f(s)` の最小が答え

## 小さい例で確認

入力
```text
2 3
8 10
4 3 8
```

出力
```text
14
```

公式の例と同じです。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = data[:2].tolist()
A = data[2:2 + N].tolist()
B = data[2 + N:]
top = N * (N + 1) // 2
best = np.full(top + 1, -10**18, dtype=np.int64)
best[0] = 0
for i, a in enumerate(A, 1):
    best[i:] = np.maximum(best[i:], best[:-i] + a)
j = np.arange(1, M + 1)
# s <= limit なら j * s、それより大きければ B_j
limit = np.minimum(B // j, top + 1)
order = np.argsort(limit, kind="stable")
limit = limit[order]
sum_B = np.concatenate([[0], np.cumsum(B[order])])
sum_j = np.concatenate([[0], np.cumsum(j[order])])
s = np.arange(top + 1)
k = np.searchsorted(limit, s, side="left")  # limit < s の個数
f = sum_B[k] + (sum_j[M] - sum_j[k]) * s
print(int((sum(A) - best + f).min()))
```

計算量：O(N³ + M log M)

## 間違えやすいところ

- 選べない s の best は、とても小さい値にしておきます。

## 覚えておきたいこと

最大流のグラフが大きすぎるときは、**最小カットの式**を書いて、何だけで決まるかを調べる。
