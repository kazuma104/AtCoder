# ABC296 G - Polygon and Points

[問題ページ](https://atcoder.jp/contests/abc296/tasks/abc296_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：下側と上側の折れ線に分ける**

## 問題の要約

凸多角形と Q 個の点があります。それぞれの点が、内側（IN）、外側（OUT）、周の上（ON）のどれかを答えてください。

- N, Q ≤ 2×10^5

## 考え方

1つの点を全部の辺とくらべると、`N × Q` で間に合いません。

凸多角形の周を、一番左の点と一番右の点で、**下側の折れ線**と**上側の折れ線**に分けます。どちらも、左から右へ x が増えていきます。

点 (a, b) について、

1. a が多角形の x の範囲の外なら OUT
2. 下側の折れ線で、a をはさむ辺を**二分探索**で見つけ、点がその辺より上か、下か、ちょうど上にあるかを調べる
3. 上側の折れ線でも同じことをする

下側より上、上側より下なら IN、どちらかにぴったり乗っていれば ON です。

上か下かは、**外積**の符号で判定します。整数だけで計算できるので、誤差はありません。

左右の端が縦の辺になっているときは、x が端と同じで、範囲の中にあれば ON です。

## 小さい例で確認

入力
```text
4
0 0
4 0
4 4
0 4
3
2 2
0 3
5 1
```

出力
```text
IN
ON
OUT
```

(0, 3) は左の縦の辺の上です。

## コード

```python
import sys
from bisect import bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    P = [(data[2 * i + 1], data[2 * i + 2]) for i in range(N)]
    # 一番左（同じなら下）から始めて、反時計回り
    s = P.index(min(P))
    P = P[s:] + P[:s] + [P[s]]
    left = P[0][0]
    right = max(x for x, y in P)
    i = next(k for k, p in enumerate(P) if p[0] == right)
    lower = P[:i + 1]
    if P[i + 1][0] == right:  # 右端が縦の辺
        i += 1
    upper = P[i:][::-1]  # 左から右へ
    if upper[1][0] == left:  # 左端が縦の辺
        upper = upper[1:]
    lower_x = [x for x, y in lower]
    upper_x = [x for x, y in upper]

    def side(line, xs, a, b):  # 折れ線より上なら正、下なら負
        k = min(bisect_right(xs, a), len(xs) - 1)
        x1, y1 = line[k - 1]
        x2, y2 = line[k]
        return (x2 - x1) * (b - y1) - (y2 - y1) * (a - x1)

    out = []
    pos = 2 * N + 2
    for _ in range(data[2 * N + 1]):
        a, b = data[pos], data[pos + 1]
        pos += 2
        if a < left or a > right:
            out.append("OUT")
            continue
        low = side(lower, lower_x, a, b)
        high = side(upper, upper_x, a, b)
        if low < 0 or high > 0:
            out.append("OUT")
        elif low == 0 or high == 0 or a == left or a == right:
            out.append("ON")
        else:
            out.append("IN")
    print("\n".join(out))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- 縦の辺は、下側にも上側にも入れません。端の x だけ別に扱います。

## 覚えておきたいこと

凸多角形は、**下側と上側の折れ線**に分けると、二分探索が使える。
