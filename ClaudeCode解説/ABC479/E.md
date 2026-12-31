# ABC479 E - Cut and Add

[問題ページ](https://atcoder.jp/contests/abc479/tasks/abc479_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい方なら全体に足して、部分木から引く**

## 問題の要約

N 頂点（奇数）の木があります。辺 i を取り除いて2つに分け、頂点の多い方の全部の頂点に i を足す（辺はもとにもどす）ことを、i = 1〜N−1 について行います。最後の、全部の頂点の値を求めてください。

- N < 2×10^5

## 考え方

頂点 1 を根とします。辺 i を取ると、下の頂点 c の**部分木**と、それ以外に分かれます。

- 部分木の方が多い：部分木の全部に i を足す
- 部分木の方が少ない：それ以外に i を足す。これは、「**全部の頂点に i を足し、部分木から i を引く**」ことと同じ

どちらも、「全体に足す数」と「部分木に足す数」だけで表せます。

部分木に足す数は、c にしるしとして書いておき、最後に根から順に、親の値を子へ足していけば、全部の頂点の値になります。

## 小さい例で確認

入力
```text
5
1 2
2 3
3 4
4 5
```

出力
```text
7 8 10 7 3
```

辺 1 は 2〜5 に、辺 2 は 3〜5 に、辺 3 は 1〜3 に、辺 4 は 1〜4 に足します。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, N):
        a, b = data[2 * i - 1], data[2 * i]
        graph[a].append((b, i))
        graph[b].append((a, i))
    parent = [0] * (N + 1)
    edge = [0] * (N + 1)  # 親への辺の番号
    order = [1]
    for v in order:
        for u, i in graph[v]:
            if u != parent[v]:
                parent[u] = v
                edge[u] = i
                order.append(u)
    size = [1] * (N + 1)
    for v in reversed(order):
        size[parent[v]] += size[v]
    x = [0] * (N + 1)
    for v in order[1:]:
        if 2 * size[v] > N:
            x[v] = edge[v]
        else:
            x[1] += edge[v]
            x[v] = -edge[v]
    for v in order[1:]:
        x[v] += x[parent[v]]
    print(*x[1:])


main()
```

計算量：O(N)

## 間違えやすいところ

- 多い方の頂点に1つずつ足すと、O(N²) になります。

## 覚えておきたいこと

「部分木の外に足す」は、**全体に足して、部分木から引く**。
