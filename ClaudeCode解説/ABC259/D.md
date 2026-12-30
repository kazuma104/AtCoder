# ABC259 D - Circumferences

[問題ページ](https://atcoder.jp/contests/abc259/tasks/abc259_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：円を頂点、触れ合いを辺にする**

## 問題の要約

N 個の円の円周の上だけを通って、点 s から点 t に行けるか判定してください。

- N ≤ 3000

## 考え方

円を**頂点**、円周が触れ合っている（または交わっている）ことを**辺**と考えます。s が乗っている円から、t が乗っている円まで行けるかを調べればよいです。

### 2つの円の円周が共通の点を持つ条件

中心の距離を d、半径を r1, r2 とすると、

```
|r1 − r2| ≤ d ≤ r1 + r2
```

左側を満たさないときは、片方がもう片方の中に入っています。ルートを使うと誤差が出るので、**全部2乗して整数のままくらべ**ます。

円は3000個なので、1つの円とほかの全部を numpy でまとめてくらべ、幅優先探索をします。

## 小さい例で確認

入力
```text
2
0 1 5 0
0 0 1
3 0 2
```

出力
```text
Yes
```

2つの円は (1, 0) で触れています。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.read().split(), dtype=np.int64)
N = int(data[0])
sx, sy, tx, ty = data[1:5]
x, y, r = data[5:].reshape(N, 3).T

start = (x - sx) ** 2 + (y - sy) ** 2 == r * r  # s が乗っている円
goal = (x - tx) ** 2 + (y - ty) ** 2 == r * r
seen = start.copy()
stack = np.nonzero(start)[0].tolist()
while stack:
    i = stack.pop()
    d = (x - x[i]) ** 2 + (y - y[i]) ** 2
    touch = (d <= (r + r[i]) ** 2) & (d >= (r - r[i]) ** 2)
    new = np.nonzero(touch & ~seen)[0]
    seen[new] = True
    stack += new.tolist()
print("Yes" if (seen & goal).any() else "No")
```

計算量：O(N²)

## 間違えやすいところ

- 一方の円がもう一方の完全に内側にあるときは、つながっていません。

## 覚えておきたいこと

図形の「つながり」は、**グラフに直して**探索する。くらべるのは2乗のまま整数で。
