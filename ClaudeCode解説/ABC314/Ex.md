# ABC314 Ex - Disk and Segments

[問題ページ](https://atcoder.jp/contests/abc314/tasks/abc314_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番遠い線分までの距離は、すり鉢の形**

## 問題の要約

平面上に N 本の線分があります。全部の線分に触れる円（中も含む）の、最小の半径を求めてください。

- N ≤ 100、座標は 0〜1000

## 考え方

円の中心を p とすると、必要な半径は、「p から**一番遠い線分までの距離**」です。これを `f(p)` とし、最小値を求めます。

### すり鉢の形

1本の線分までの距離は、p を動かしたとき、下に凸（すり鉢の形）です。凸な関数の最大値も凸なので、f も凸です。

凸な関数の最小値は、**三分探索**で求まります。範囲の中の2点をくらべて、大きい方の外側を捨てていきます。

### 2次元の場合

x を決めたとき、y を動かした最小値を `g(x)` とすると、g も凸です。だから、x の三分探索の中で、y の三分探索をします。

1つの点での計算は、numpy で全部の線分についてまとめて行います。

## 小さい例で確認

入力
```text
4
1 1 1 2
3 1 5 1
1 4 2 3
3 3 4 4
```

出力
```text
1.250000000000000
```

4本の線分の全部から 1.25 以内にある中心があります。

## コード

```python
import numpy as np


def main():
    N = int(input())
    data = np.array([list(map(int, input().split())) for _ in range(N)], dtype=float)
    ax, ay, bx, by = data.T
    dx, dy = bx - ax, by - ay
    length2 = dx * dx + dy * dy

    def farthest(x, y):  # x, y は同じ長さの列でもよい（縦に並べて計算する）
        px, py = x[:, None] - ax, y[:, None] - ay
        t = np.clip((px * dx + py * dy) / length2, 0, 1)
        return ((px - t * dx) ** 2 + (py - t * dy) ** 2).max(axis=1)

    def best_y(xs):  # それぞれの x について、y を動かした最小値
        low = np.zeros(len(xs))
        high = np.full(len(xs), 1000.0)
        for _ in range(55):
            m1 = (2 * low + high) / 3
            m2 = (low + 2 * high) / 3
            left = farthest(xs, m1) < farthest(xs, m2)
            high = np.where(left, m2, high)
            low = np.where(left, low, m1)
        return farthest(xs, low)

    low, high = 0.0, 1000.0
    for _ in range(12):  # 20 個の点で調べて、範囲を約 1/10 にする
        xs = np.linspace(low, high, 20)
        i = int(best_y(xs).argmin())
        low, high = xs[max(i - 1, 0)], xs[min(i + 1, 19)]
    print(f"{float(best_y(np.array([low]))[0]) ** 0.5:.15f}")


main()
```

計算量：O(N × 12 × 20 × 55)

## 間違えやすいところ

- 線分の端が一番近いこともあります。位置 t を 0〜1 の範囲に収めます。

## 覚えておきたいこと

**凸な関数の最大値は凸**。2次元なら、三分探索の中で三分探索をする。
