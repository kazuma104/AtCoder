# ABC151 F - Enclose All

[問題ページ](https://atcoder.jp/contests/abc151/tasks/abc151_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：候補の中心を全部試す**

## 問題の要約

平面上の N 個の点を全部含む円の、最小の半径を求めてください。

- N ≤ 50

## 考え方

一番小さい円は、必ず次のどちらかです。

- 2点を**直径の両端**とする円
- 3点を**通る**円

そうでなければ、もう少し円を小さくできるからです。

だから、中心の候補は「2点の真ん中」と「3点の外心（3点から等しい距離の点）」だけです。約2万個の候補を全部試し、それぞれ「一番遠い点までの距離」を求めて、その最小値が答えです。

3点が一直線に並ぶときは、外心がないので飛ばします。

## 小さい例で確認

入力
```text
2
0 0
1 0
```

出力
```text
0.5
```

真ん中 (0.5, 0) が中心です。

## コード

```python
from itertools import combinations
from math import sqrt

N = int(input())
points = [tuple(map(int, input().split())) for _ in range(N)]

centers = []
for (x1, y1), (x2, y2) in combinations(points, 2):
    centers.append(((x1 + x2) / 2, (y1 + y2) / 2))

for (ax, ay), (bx, by), (cx, cy) in combinations(points, 3):
    # a を原点に動かして計算する
    bx, by, cx, cy = bx - ax, by - ay, cx - ax, cy - ay
    d = 2 * (bx * cy - by * cx)
    if d == 0:  # 一直線
        continue
    b2 = bx * bx + by * by
    c2 = cx * cx + cy * cy
    centers.append((ax + (cy * b2 - by * c2) / d, ay + (bx * c2 - cx * b2) / d))

best = min(max((px - x)**2 + (py - y)**2 for px, py in points) for x, y in centers)
print(sqrt(best))
```

計算量：O(N⁴)

## 間違えやすいところ

- 2点の候補だけでは足りません。正三角形では、外心が中心になります。

## 覚えておきたいこと

図形の最適な答えは、**少ない点で決まる候補**に限られることが多い。
