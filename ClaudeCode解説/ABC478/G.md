# ABC478 G - Division Point Hull

[問題ページ](https://atcoder.jp/contests/abc478/tasks/abc478_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左半分と右半分の凸包の、ミンコフスキー和**

## 問題の要約

N 個の点 P_i があります。i < j の全部の組について、線分 P_i P_j を p : q に分ける点を考えます。この点全部の凸包の面積を、既約分数で求めてください。

- N ≤ 10^5、p < q ≤ 10

## 考え方

分ける点は `(q P_i + p P_j) ÷ (p + q)` です。`q P_i + p P_j` を考え、最後に面積を `(p + q)²` で割ります。

### 分割統治

点の列を半分に分けます。i が左半分、j が右半分の組は、全部使えます。このとき、`{q P_i + p P_j}` の凸包は、「q 倍した左の凸包」と「p 倍した右の凸包」の**ミンコフスキー和**です。

これは、2つの凸包の辺を、**傾きの順に混ぜてつなぐ**だけで作れます。点の数は、2つの凸包の点の数の合計です。

両方が同じ半分にある組は、再帰で求めます。3つの結果を合わせて、もう一度凸包にします。

### 持つ形

範囲ごとに、「点の凸包」と「組の凸包」を持ちます。どちらも、下側と上側に分け、x の順に並べておきます。上側は、y の符号を逆にすれば、下側と同じ処理になります。

点 (x, y) は、`（x × 2^30 + y）` のように1つの整数にすると、並べ替えが速くなります。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 1 2
0 0
3 0
0 3
```

出力
```text
1 1
```

(1, 0), (0, 1), (2, 1) の三角形です。面積は 1 です。

## コード

```python
import sys
from math import gcd


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, p, q = data[0], data[1], data[2]
    SHIFT = 30
    HALF = 1 << 29
    MASK = (1 << 30) - 1

    # 点は (x << 30) + y + HALF と書く（y はマイナスのこともある）
    def lower(points):  # 並んだ点の、下側の凸包
        hull = []
        xs, ys = [], []
        n = 0
        for w in points:
            x, y = w >> SHIFT, (w & MASK) - HALF
            if n and xs[-1] == x:
                continue  # 同じ x では、y の小さい方だけ
            while n >= 2:
                x1, y1, x2, y2 = xs[-2], ys[-2], xs[-1], ys[-1]
                if (x2 - x1) * (y - y2) <= (y2 - y1) * (x - x2):
                    xs.pop()
                    ys.pop()
                    hull.pop()
                    n -= 1
                else:
                    break
            xs.append(x)
            ys.append(y)
            hull.append(w)
            n += 1
        return hull

    def add(a, b):  # q × a + p × b の下側の凸包（辺を傾きの順に混ぜる）
        ax = [(w >> SHIFT) * q for w in a]
        ay = [((w & MASK) - HALF) * q for w in a]
        bx = [(w >> SHIFT) * p for w in b]
        by = [((w & MASK) - HALF) * p for w in b]
        i = j = 0
        n, m = len(a) - 1, len(b) - 1
        out = [(ax[0] + bx[0] << SHIFT) + ay[0] + by[0] + HALF]
        while i < n or j < m:
            if j == m or i < n and (ay[i + 1] - ay[i]) * (bx[j + 1] - bx[j]) <= (by[j + 1] - by[j]) * (ax[i + 1] - ax[i]):
                i += 1
            else:
                j += 1
            out.append((ax[i] + bx[j] << SHIFT) + ay[i] + by[j] + HALF)
        return out

    def solve(sign):  # sign = -1 なら、上側を上下逆にしたもの
        single = []
        for i in range(3, 3 + 2 * N, 2):
            single.append([(data[i] << SHIFT) + sign * data[i + 1] + HALF])
        pair = [[] for _ in range(N)]
        while len(single) > 1:  # 隣同士を合わせていく
            s2, p2 = [], []
            for k in range(0, len(single) - 1, 2):
                a, b = single[k], single[k + 1]
                p2.append(lower(sorted(pair[k] + pair[k + 1] + add(a, b))))
                s2.append(lower(sorted(a + b)))
            if len(single) % 2:
                s2.append(single[-1])
                p2.append(pair[-1])
            single, pair = s2, p2
        # 下側の折れ線と x 軸の間の面積の 2 倍
        area = 0
        line = [(w >> SHIFT, (w & MASK) - HALF) for w in pair[0]]
        for (x1, y1), (x2, y2) in zip(line, line[1:]):
            area += (x2 - x1) * (y1 + y2)
        return area

    area = -solve(-1) - solve(1)  # （上側） - （下側）
    down = 2 * (p + q) ** 2
    g = gcd(area, down)
    print(area // g, down // g)


main()
```

計算量：O(N log N)（ほぼ）

## 間違えやすいところ

- i と j の順番があります。全部の組の凸包とは違います。

## 覚えておきたいこと

「左から1つ、右から1つ」の和の凸包は、**ミンコフスキー和**（辺を傾きの順に混ぜる）。i < j の条件は、分割統治で外す。
