# ABC369 F - Gather Coins

[問題ページ](https://atcoder.jp/contests/abc369/tasks/abc369_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行の順に並べて、列の最長増加部分列**

## 問題の要約

H×W のマスを、左上から右下まで、右か下だけに進みます。落ちている N 枚のコインを、できるだけ多く拾う道を1つ答えてください。

- H, W, N ≤ 2×10^5

## 考え方

コイン (r, c) の後に (r', c') を拾えるのは、`r ≤ r'` かつ `c ≤ c'` のときです。

コインを (r, c) の小さい順に並べると、r の条件はいつも成り立つので、列 c だけを見て、「減らない（同じでもよい）一番長い部分列」を探せばよいです。

**最長増加部分列**の方法（二分探索）で求めます。同じ値もよいので、`bisect_right` を使います。

道を作るため、それぞれのコインについて、「1つ前に拾うコイン」も記録しておきます。最後のコインから逆にたどり、コインの間を下、右の順に進む道をつなげます。

## 小さい例で確認

入力
```text
2 2 1
1 2
```

出力
```text
1
RD
```

右に進めばコインを拾えます。

## コード

```python
import sys
from bisect import bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, N = data[:3]
    coins = sorted(zip(data[3::2], data[4::2]))
    tails = []  # 長さごとの、最後の列の最小
    who = []  # そのコインの番号
    before = [-1] * N
    for i, (r, c) in enumerate(coins):
        k = bisect_right(tails, c)
        if k:
            before[i] = who[k - 1]
        if k == len(tails):
            tails.append(c)
            who.append(i)
        else:
            tails[k] = c
            who[k] = i
    route = [(H, W)]
    i = who[-1]
    while i >= 0:
        route.append(coins[i])
        i = before[i]
    route.append((1, 1))
    route.reverse()
    path = []
    for (a, b), (c, d) in zip(route, route[1:]):
        path.append("D" * (c - a) + "R" * (d - b))
    print(len(tails))
    print("".join(path))


main()
```

計算量：O(N log N + H + W)

## 間違えやすいところ

- 同じ列のコインは、続けて拾えます。`bisect_left` だと少なく数えます。

## 覚えておきたいこと

「右下にだけ進む」は、**片方で並べて、もう片方の最長増加部分列**。
