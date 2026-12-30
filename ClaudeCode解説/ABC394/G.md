# ABC394 G - Dense Buildings

[問題ページ](https://atcoder.jp/contests/abc394/tasks/abc394_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：通れる一番高い階を、つなぐ順番の木で調べる**

## 問題の要約

H×W の区画に、F 階建てのビルがあります。階段（同じビルの1階上下）と、隣のビルの同じ階への通路で移動します。(A, B) のビルの Y 階から (C, D) のビルの Z 階まで行くときの、**階段**の回数の最小を、Q 回答えてください。

- H, W ≤ 500、Q ≤ 2×10^5

## 考え方

通る道のビルの中で、一番低いものの高さを m とします。通路はただなので、m 階以下にいれば、道の全部のビルを通りぬけられます。

- Y も Z も m より高いなら、m 階まで下りて、また上がる：`(Y − m) + (Z − m)`
- どちらかが m 以下なら、低い方の階で通りぬけられる：`|Y − Z|`

まとめると、`x = min(m, Y, Z)` として `Y + Z − 2x` です。m は大きいほどよいので、**「道の一番低いビル」を最大にした値**が必要です。

### 高い順につなぐ

隣同士の区画の間に、`min(2つの高さ)` という値の辺を考えます。辺を**大きい順**に UnionFind でつないでいくと、2つの区画が初めてつながったときの辺の値が m です。

質問のたびにつなぎ直すのは大変なので、UnionFind の木をそのまま残します。大きさの小さい方を大きい方の下に付け、道を短くしなければ、木の深さは log 以下です。頂点ごとに、「何番目の辺で親に付いたか」を覚えておきます。

2つの区画から、**早く付いた方**を順に上へ登らせて、出会うまでの、一番遅い辺が答えです。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 3
12 10 6
1 1 3
8 6 7
3
1 1 10 3 1 6
1 1 6 1 2 4
1 1 1 3 3 7
```

出力
```text
10
2
6
```

公式の例と同じです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W = data[0], data[1]
    n = H * W
    F = data[2:2 + n]
    edges = []  # 値 * 2^20 + 区画 * 2 + 向き、という 1 つの整数にする
    for v in range(n):
        if v % W + 1 < W:
            edges.append(min(F[v], F[v + 1]) << 20 | v << 1)
        if v + W < n:
            edges.append(min(F[v], F[v + W]) << 20 | v << 1 | 1)
    edges.sort(reverse=True)
    parent = list(range(n))
    size = [1] * n
    last = len(edges)
    when = [last] * n  # 親に付いたのは、何番目の辺か
    for i, e in enumerate(edges):
        v = (e & 1048575) >> 1
        u = v + (W if e & 1 else 1)
        while parent[v] != v:
            v = parent[v]
        while parent[u] != u:
            u = parent[u]
        if u != v:
            if size[u] > size[v]:
                u, v = v, u
            parent[u] = v
            size[v] += size[u]
            when[u] = i
    p = 2 + n
    out = []
    for q in range(p + 1, p + 1 + 6 * data[p], 6):
        a, b, y, c, d, z = data[q:q + 6]
        u, v = (a - 1) * W + b - 1, (c - 1) * W + d - 1
        x = y if y < z else z
        i = -1
        while u != v:
            if when[u] > when[v]:
                u, v = v, u
            i = when[u]
            u = parent[u]
        if i >= 0 and edges[i] >> 20 < x:
            x = edges[i] >> 20
        out.append(y + z - 2 * x)
    print("\n".join(map(str, out)))


main()
```

計算量：O(HW log HW + Q log HW)

## 間違えやすいところ

- 同じビルの中の移動なら、`|Y − Z|` です。

## 覚えておきたいこと

「道の途中の最小を、最大にする」は、**大きい辺からつなぐ**。UnionFind の木を残しておくと、何回でも調べられる。
