# ABC411 F - Contraction

[問題ページ](https://atcoder.jp/contests/abc411/tasks/abc411_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：隣の集合を、小さい方から大きい方へまとめる**

## 問題の要約

単純なグラフの頂点 i に、駒 i が置かれています。Q 回、もとの辺 X_i の両はしの駒がある頂点が違っていれば、その間の辺を**縮約**します（1つの頂点にまとめ、同じ辺が重なったら1本にする）。毎回、辺の数を答えてください。

- N, M, Q ≤ 3×10^5

## 考え方

もとの辺でつながっていた2つの駒は、別の頂点にある限り、必ず辺で結ばれています（縮約しても、辺がなくなるのは、同じ頂点になったときだけ）。だから、まとめる条件は「違う頂点にいる」だけです。

頂点ごとに、**隣の頂点の集合**を持ちます。a と b をまとめるとき、a の隣が多いとして、

1. a と b の間の辺を消す（辺が1本減る）
2. b の隣 u を1つずつ、a につなぎかえる。u が、もう a の隣だったら、辺が1本減る

隣が少ない方を動かすので（**小さい方を大きい方へ**）、1本の辺が動く回数は log 回くらいで済みます。

駒が今どの頂点にいるかは、**UnionFind** で調べます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 5
1 2
1 3
2 3
2 4
3 4
3
1 2 5
```

出力
```text
3
1
0
```

1 と 2 をまとめると、{12}−3, {12}−4, 3−4 の3本です。2つ目は 1−3 なので、まとめて {123}−4 の1本になります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    U, V = data[2:2 + 2 * M:2], data[3:2 + 2 * M:2]
    near = [set() for _ in range(N + 1)]
    for u, v in zip(U, V):
        near[u].add(v)
        near[v].add(u)
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    edges = M
    out = []
    for x in data[3 + 2 * M:]:
        a, b = find(U[x - 1]), find(V[x - 1])
        if a != b:
            if len(near[a]) < len(near[b]):
                a, b = b, a
            parent[b] = a
            near[a].discard(b)
            near[b].discard(a)
            edges -= 1
            big = near[a]
            for u in near[b]:
                near[u].discard(b)
                if u in big:
                    edges -= 1
                else:
                    big.add(u)
                    near[u].add(a)
            near[b] = set()
        out.append(edges)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + (M + Q) log M)

## 間違えやすいところ

- 大きい方を動かすと、何回も同じ辺を動かすことになります。

## 覚えておきたいこと

集合をまとめる問題は、**小さい方を大きい方に入れる**。頂点の番号は UnionFind。
