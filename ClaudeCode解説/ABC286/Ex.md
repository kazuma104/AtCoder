# ABC286 Ex - Don't Swim

[問題ページ](https://atcoder.jp/contests/abc286/tasks/abc286_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2点も入れて、輪ゴムをかける**

## 問題の要約

凸多角形 C と、その外にある2点 S, T があります。C の内側を通らずに S から T へ行く最短の距離を求めてください（周の上は通ってよい）。

- N ≤ 10^5

## 考え方

S と T を結ぶまっすぐな線が C の内側を通らなければ、答えは**まっすぐな距離**です。

通るときは、C にそって回り込みます。最短の道は、糸をぴんと張った形になります。これは、「C と S と T の**全部を輪ゴムで囲んだ形**（凸包）」の周にそって、S から T へ行く道です。右回りと左回りの2つがあるので、短い方を選びます。

### 場合分けを簡単にする

全部の点の凸包を作ったとき、

- S か T のどちらかが凸包の頂点に**ならない** → まっすぐな線は C の内側を通らない（例：S が、T と C の間にある）→ まっすぐな距離
- 両方とも頂点になる → 周にそった2つの道の短い方。まっすぐ行けるときは S と T が凸包の上で**隣同士**になっているので、短い方はまっすぐな距離と同じになる

だから、この2通りだけで済みます。

## 小さい例で確認

入力
```text
4
0 0
2 0
2 2
0 2
-1 1
3 1
```

出力
```text
4.82842712474619
```

√2 + 2 + √2 です。

## コード

```python
import sys
from math import hypot


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    points = [(data[i], data[i + 1]) for i in range(1, 2 * N + 5, 2)]
    S, T = points[N], points[N + 1]

    def distance(p, q):
        return hypot(p[0] - q[0], p[1] - q[1])

    def half(points):  # 凸包の半分
        hull = []
        for x, y in points:
            while len(hull) >= 2:
                (a, b), (c, d) = hull[-2], hull[-1]
                if (c - a) * (y - b) - (d - b) * (x - a) > 0:
                    break
                hull.pop()
            hull.append((x, y))
        return hull[:-1]

    points = sorted(set(points))
    hull = half(points) + half(points[::-1])
    if S == T or S not in hull or T not in hull:
        print(distance(S, T))
        return
    i, j = sorted((hull.index(S), hull.index(T)))
    lengths = [distance(hull[k - 1], hull[k]) for k in range(len(hull))]
    one = sum(lengths[i + 1:j + 1])  # i から j まで
    print(min(one, sum(lengths) - one))


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 向きの判定は、整数のまま計算します。座標が 10^9 なので、小数だと誤差が出ます。

## 覚えておきたいこと

障害物を回り込む最短の道は、**輪ゴム（凸包）の周**にそう。
