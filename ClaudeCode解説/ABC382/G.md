# ABC382 G - Tile Distance 3

[問題ページ](https://atcoder.jp/contests/abc382/tasks/abc382_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ブロックの辺を点と見て、その間の距離を式にする**

## 問題の要約

平面が K×K のブロックに分かれ、ブロックごとに、1×K の細長いタイルが K 枚、横向きか縦向き（市松模様）に並んでいます。隣のタイルへ移ることをくり返して、S のタイルから T のタイルまで行く最小の回数を求めてください（T ≤ 10^4 個）。

- 2 ≤ K ≤ 10^16

## 考え方

### ブロックの辺

隣り合う2つのブロックの間の辺には、それに**ぴったり沿ったタイル**が、必ず1枚あります（縦の辺なら、縦向きのブロックの一番はしのタイル）。この「辺のタイル」を点と考えます。

- 角でつながる、縦の辺と横の辺の間：1 回で移れる
- 細長いタイルのブロックを、長い向きに通りぬける（向かい合う辺）：2 回
- 並んだ向きに通りぬける（向かい合う辺）：K − 1 回

ブロックの半分を1として、辺の真ん中の座標で表すと、1つ目は「斜めに (±1, ±1)」動くことです。

### 辺から辺まで

K ≥ 3 なら、向かい合う辺へは、斜め2回で行くのと同じか、それより多くかかります。だから、辺の間の距離は `max(|dx|, |dy|)` です。

K = 2 のときだけ、並んだ向きに通りぬけるのが 1 回で済み、得をします。縦の辺から縦の辺へ、横に n ブロック、縦に m ブロック（n ≥ m）進むとき、

- まっすぐ進むのは n − m 回で、そのたびに、ブロックの向きが交互に変わる
- だから、最初のブロックが縦向きなら `(n − m + 1) ÷ 2` 回、横向きなら `(n − m) ÷ 2` 回だけ得をする

全部で `2n − （得をする回数）` です。始まりと終わりの辺の向きがそろわないときは、最初や最後に斜めの1回を試します。

### タイルから辺まで

S のタイルから、自分のブロックの4つの辺までの回数は、長い向きのはしなら 1 回、並んだ向きのはしなら、間の枚数です。T も同じです。4 × 4 通りの組の最小が答えです。同じブロックの中なら、番号の差も候補になります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
3 0 0 1 8
2 -3 5 10 10
```

出力
```text
6
12
```

1つ目は、横向きのタイルから、横の辺の方へ斜めに進んでいきます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = []

    def tile(K, x, y):  # (縦向きか, ブロック, ブロックの中の番号)
        i, j = x // K, y // K
        vertical = (i + j) % 2
        return vertical, i, j, (x % K if vertical else y % K)

    def edges(K, t):  # (辺の座標, 回数)。ブロック (i, j) の中心は (2i+1, 2j+1)
        vertical, i, j, k = t
        x, y = 2 * i + 1, 2 * j + 1
        if vertical:
            return ((x - 1, y, k), (x + 1, y, K - 1 - k), (x, y - 1, 1), (x, y + 1, 1))
        return ((x, y - 1, k), (x, y + 1, K - 1 - k), (x - 1, y, 1), (x + 1, y, 1))

    def cheap(x1, y1, x2, y2):  # K = 2 のとき、同じ向きの辺の間
        if x1 % 2 == 1:  # 横の辺なら、縦と横を入れかえる
            x1, y1, x2, y2 = y1, x1, y2, x2
            other = 0
        else:
            other = 1
        n, m = abs(x1 - x2) // 2, abs(y1 - y2) // 2
        if n <= m:
            return 2 * m
        # 進む向きの最初のブロックの種類
        i = x1 // 2 if x2 > x1 else x1 // 2 - 1
        j = (y1 - 1) // 2
        good = (i + j) % 2 == other
        s = n - m
        return 2 * n - ((s + 1) // 2 if good else s // 2)

    steps = ((0, 0, 0), (1, 1, 1), (1, -1, 1), (-1, 1, 1), (-1, -1, 1))
    for q in range(1, len(data), 5):
        K, sx, sy, tx, ty = data[q:q + 5]
        s, t = tile(K, sx, sy), tile(K, tx, ty)
        best = 1 << 62
        if s[:3] == t[:3]:
            best = abs(s[3] - t[3])
        E, F = edges(K, s), edges(K, t)
        for x1, y1, c in E:
            for x2, y2, d in F:
                dx, dy = abs(x1 - x2), abs(y1 - y2)
                e = c + d + (dx if dx > dy else dy)
                if e < best:
                    best = e
        if K == 2:
            A = [(x + dx, y + dy, c + e) for x, y, c in E for dx, dy, e in steps]
            B = [(x + dx, y + dy, c + e) for x, y, c in F for dx, dy, e in steps]
            for x1, y1, c in A:
                for x2, y2, d in B:
                    if (x1 - x2) % 2 == 0 and c + d < best:
                        e = c + d + cheap(x1, y1, x2, y2)
                        if e < best:
                            best = e
        out.append(best)
    print("\n".join(map(str, out)))


main()
```

計算量：O(T)

## 間違えやすいところ

- K = 2 のときだけ、まっすぐ通りぬける方が得になります。

## 覚えておきたいこと

くり返しの平面での距離は、**通りやすい場所（ブロックの辺）を点にして**、間の距離を式で求める。
