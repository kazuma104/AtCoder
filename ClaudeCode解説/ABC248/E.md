# ABC248 E - K-colinear Line

[問題ページ](https://atcoder.jp/contests/abc248/tasks/abc248_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：点ごとに方向を集計**

## 問題の要約

平面の N 個の点のうち、K 個以上を通る直線は何本ありますか（無数にあるなら Infinity）。

- N ≤ 300

## 考え方

K = 1 なら、1点を通る直線は無数にあるので `Infinity` です。

K ≥ 2 のとき、点 i から見て、ほかの点がどの**方向**にあるかを調べます。同じ方向（反対向きも同じとする）の点が c 個あれば、i を通ってちょうど `c + 1` 個の点を通る直線が1本あります。

方向は、`(dx, dy)` を最大公約数で割り、向きをそろえて表します。

m 個の点を通る直線は、その m 個の点からそれぞれ1回ずつ、合計 **m 回**見つかります。だから、「m 個の点を通る」と見つかった回数を数えておき、最後に m で割ります。

## 小さい例で確認

入力
```text
4 3
0 0
1 1
2 2
0 5
```

出力
```text
1
```

(0,0), (1,1), (2,2) を通る直線です。

## コード

```python
from math import gcd

N, K = map(int, input().split())
points = [tuple(map(int, input().split())) for _ in range(N)]
if K == 1:
    print("Infinity")
else:
    found = [0] * (N + 1)  # found[m] = m 個の点を通る直線が見つかった回数
    for i in range(N):
        x, y = points[i]
        count = {}
        for j in range(N):
            if j != i:
                dx, dy = points[j][0] - x, points[j][1] - y
                g = gcd(dx, dy)
                if dx < 0 or (dx == 0 and dy < 0):
                    g = -g  # 向きをそろえる
                direction = (dx // g, dy // g)
                count[direction] = count.get(direction, 0) + 1
        for c in count.values():
            found[c + 1] += 1
    print(sum(found[m] // m for m in range(K, N + 1)))
```

計算量：O(N² log 10^9)

## 間違えやすいところ

- 傾きを小数で計算すると、誤差で違う直線を同じと思ってしまうことがあります。

## 覚えておきたいこと

直線の方向は、**最大公約数で割って向きをそろえた整数の組**で表す。
