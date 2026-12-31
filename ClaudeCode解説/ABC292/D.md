# ABC292 D - Unicyclic Components

[問題ページ](https://atcoder.jp/contests/abc292/tasks/abc292_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：かたまりごとに、頂点と辺を数える**

## 問題の要約

N 頂点 M 辺のグラフ（同じ頂点をつなぐ辺や、同じ2点をつなぐ辺が何本もあってよい）で、どの連結成分も「頂点の数 = 辺の数」になっているか判定してください。

- N, M ≤ 2×10^5

## 考え方

**UnionFind** で、つながっている頂点をまとめます。

その後、代表の頂点ごとに、

- 頂点の数：それぞれの頂点の代表に +1
- 辺の数：それぞれの辺の、片方の端の代表に +1

を数えます。全部の代表で2つが同じなら Yes です。

## 小さい例で確認

入力
```text
3 3
2 3
1 1
2 3
```

出力
```text
Yes
```

{1} は辺1本、{2, 3} は辺2本です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    U = data[2::2]
    V = data[3::2]
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for u, v in zip(U, V):
        parent[find(u)] = find(v)
    difference = [0] * (N + 1)  # 頂点の数 - 辺の数
    for v in range(1, N + 1):
        difference[find(v)] += 1
    for u in U:
        difference[find(u)] -= 1
    print("Yes" if not any(difference) else "No")


main()
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 全体で N = M でも、かたまりごとに見ると違うことがあります。

## 覚えておきたいこと

連結成分ごとの数は、**代表の頂点に集めて**数える。
