# ABC422 E - Colinear

[問題ページ](https://atcoder.jp/contests/abc422/tasks/abc422_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：でたらめに2点を選べば、4分の1で当たる**

## 問題の要約

平面上の N 個の点（N は奇数）のうち、過半数を通る直線があるか判定し、あれば出力してください。

- N ≤ 5×10^5

## 考え方

過半数の点を通る直線があるとします。でたらめに1点を選ぶと、2分の1より大きい確率で、その直線の上にあります。だから、**2点を選ぶと、約4分の1の確率で、2点ともその直線の上**です。

そこで、

1. でたらめに違う2点を選ぶ
2. その2点を通る直線の上に、何個の点があるか数える
3. 過半数なら、それが答え

を 100 回くり返します。答えの直線があるのに、100 回とも外れる確率は、`(3/4)^100` ≒ 3×10^{-13} で、とても小さいです。

2点 (x1, y1), (x2, y2) を通る直線は、`a = y2 − y1`、`b = x1 − x2`、`c = −(a x1 + b y1)` です。数えるのは numpy でまとめて行います。

## 小さい例で確認

入力
```text
5
0 0
1 1
1 -1
-1 -1
-1 1
```

出力
```text
（省略）
```

(0,0), (1,1), (−1,−1) を通る直線などが答えです。

## コード

```python
import sys
import random
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
X, Y = data[1::2].copy(), data[2::2].copy()
for _ in range(100):
    i, j = random.sample(range(N), 2)
    a = int(Y[j] - Y[i])
    b = int(X[i] - X[j])
    c = -(a * int(X[i]) + b * int(Y[i]))
    if 2 * int(np.count_nonzero(a * X + b * Y == -c)) > N:
        print("Yes")
        print(a, b, c)
        break
else:
    print("No")
```

計算量：O(100 N)

## 間違えやすいところ

- 小数の傾きを使うと、誤差で間違えます。整数の式 `ax + by + c = 0` を使います。

## 覚えておきたいこと

「過半数」のものは、**でたらめに選んで確かめる**ことをくり返せば、すぐに見つかる。
