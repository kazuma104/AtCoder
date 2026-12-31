# ABC453 C - Sneaking Glances

[問題ページ](https://atcoder.jp/contests/abc453/tasks/abc453_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行ける場所と、通り過ぎた回数を全部作る**

## 問題の要約

数直線の 0.5 から始めて、N 回、右か左を選んで L_i 進みます。0 を通り過ぎる回数の最大を求めてください。

- N ≤ 20

## 考え方

向きの選び方は `2^20` = 約 100 万通りなので、**全部試せます**。

0.5 を避けるために、座標を2倍にします（1 から始めて、2 L_i ずつ動く）。座標はいつも奇数なので、0 にちょうど止まることはありません。

「今の座標」と「通り過ぎた回数」を並べた配列を持ち、1回動くたびに、右へ動いた場合と左へ動いた場合の2倍の長さにします。動く前と後で**符号が変わっていれば**、通り過ぎています。numpy でまとめて計算します。

## 小さい例で確認

入力
```text
3
1 1 5
```

出力
```text
3
```

左、右、左と動きます。

## コード

```python
import numpy as np

N = int(input())
L = list(map(int, input().split()))
place = np.array([1], dtype=np.int64)
count = np.array([0])
for x in L:
    new = np.concatenate([place + 2 * x, place - 2 * x])
    old = np.concatenate([place, place])
    count = np.concatenate([count, count]) + ((new > 0) != (old > 0))
    place = new
print(int(count.max()))
```

計算量：O(2^N)

## 間違えやすいところ

- いつも 0 の方へ動く、というやり方が、一番よいとは限りません。

## 覚えておきたいこと

2択が 20 回なら**全部試す**。座標の 0.5 は、2倍して整数にする。
