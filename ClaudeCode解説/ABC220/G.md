# ABC220 G - Isosceles Trapezium

[問題ページ](https://atcoder.jp/contests/abc220/tasks/abc220_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：垂直二等分線でまとめる**

## 問題の要約

重みの付いた N 個の点から4つを選び、面積が正の等脚台形を作ります。重みの合計の最大値を求めてください（作れなければ −1）。

- N ≤ 1000

## 考え方

等脚台形は、平行な2辺（上底と下底）が**同じ垂直二等分線**を持つ四角形です。

だから、2点の組（約50万個）について、その**垂直二等分線**を計算し、同じ線のものをまとめます。同じ線を持つ2つの組を選べば、等脚台形になります。

ただし、2つの組の**真ん中の点が同じ**だと、4点が一直線に並んでつぶれてしまうので、真ん中の点が違うものを選びます。

### 直線を整数で表す

2点の差を (dx, dy) とし、最大公約数で割って、向きもそろえます。垂直二等分線は `dx × X + dy × Y = 一定` の形なので、(dx, dy) と、右辺の値（真ん中の点を入れたもの）の3つの整数で表せます。

### 最大の2つ

組を重みの**大きい順**に見ます。その線で最初に出てきた組が最大です。次に、真ん中の点が違うものが出てきたら、最大の組と合わせて答えの候補にします。

## 小さい例で確認

入力
```text
4
0 0 1
3 0 2
1 1 3
2 1 4
```

出力
```text
10
```

x = 1.5 の線に2組あり、4点全部を使って10です。

## コード

```python
import sys
from math import gcd


def main():
    data = list(map(int, sys.stdin.read().split()))
    N = data[0]
    P = [data[i:i + 3] for i in range(1, 3 * N + 1, 3)]
    pairs = []
    for i in range(N):
        x1, y1, c1 = P[i]
        for j in range(i):
            pairs.append((c1 + P[j][2]) * 1000000 + i * 1000 + j)
    pairs.sort(reverse=True)  # 重みの大きい順

    first = {}  # 直線ごとの、最初の組（重みと真ん中の点）
    best = -1
    for code in pairs:
        w = code // 1000000
        x1, y1, _ = P[code // 1000 % 1000]
        x2, y2, _ = P[code % 1000]
        dx, dy = x1 - x2, y1 - y2
        g = gcd(dx, dy)
        if dx < 0 or (dx == 0 and dy < 0):
            g = -g
        dx //= g
        dy //= g
        sx, sy = x1 + x2, y1 + y2  # 真ん中の点の2倍
        line = (dx, dy, dx * sx + dy * sy)
        if line not in first:
            first[line] = (w, sx, sy)
        else:
            top, a, b = first[line]
            if (a, b) != (sx, sy) and top + w > best:
                best = top + w
    print(best)


main()
```

計算量：O(N² log N)

## 間違えやすいところ

- 真ん中の点が同じ2組は、4点が一直線に並びます。

## 覚えておきたいこと

対称な図形は、**対称の軸（垂直二等分線）**が同じ組をまとめる。
