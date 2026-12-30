# ABC175 E - Picking Goods

[問題ページ](https://atcoder.jp/contests/abc175/tasks/abc175_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行ごとの個数を持つDP**

## 問題の要約

R×C のマスにアイテムがあります。左上から右下へ、右か下に進みます。同じ行では3個までしか拾えません。価値の合計の最大値を求めてください。

- R, C ≤ 3000

## 考え方

1行ずつ考えます。`top[c]` を「上の行から (今の行, c) に下りてきたときの最大」とします。

`f[k][c]` を「今の行で k 個以下を拾い、列 c にいるときの最大」とします。

- k = 0：どこかの列 c' ≤ c で下りてきて、右へ進む → `top` の、左からの最大（累積の最大）
- k ≥ 1：最後に拾うのが列 c' だとすると、その前は「列 c'−1 で k−1 個以下」か「列 c' に下りてきた」。それに `v[c']` を足し、左からの最大をとる

`f[3]` が、次の行の `top` になります。

1行の計算は、numpy の `maximum.accumulate`（左からの最大）でまとめてできます。

## 小さい例で確認

入力
```text
1 5 4
1 1 5
1 2 1
1 4 6
1 5 3
```

出力
```text
14
```

同じ行なので3個まで。5 + 6 + 3 = 14 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
R, C, K = data[:3].tolist()
items = data[3:].reshape(-1, 3)
value = np.zeros((R, C), dtype=np.int64)
value[items[:, 0] - 1, items[:, 1] - 1] = items[:, 2]

top = np.zeros(C, dtype=np.int64)
for v in value:
    f = np.maximum.accumulate(top)  # 0 個
    for _ in range(3):  # 拾う個数を1つずつ増やす
        before = top.copy()  # 列 c で拾う直前の最大
        before[1:] = np.maximum(before[1:], f[:-1])
        f = np.maximum(f, np.maximum.accumulate(before + v))
    top = f
print(int(top[-1]))
```

計算量：O(RC)

## 間違えやすいところ

- 次の行に進むと、拾った個数は 0 に戻ります。

## 覚えておきたいこと

「行ごとに3個まで」は、**個数を状態に加えた** DP。
