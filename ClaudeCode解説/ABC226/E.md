# ABC226 E - Just one

[問題ページ](https://atcoder.jp/contests/abc226/tasks/abc226_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：頂点の数と辺の数**

## 問題の要約

グラフの全部の辺に向きを付けます。どの頂点からも、出ていく辺がちょうど1本になる付け方は何通りですか（998244353 で割った余り）。

- N, M ≤ 2×10^5

## 考え方

つながった部分（連結成分）ごとに考えます。

どの頂点からもちょうど1本出るので、**頂点の数 = 辺の数**でなければなりません。1つでも違う成分があれば 0 通りです。

頂点の数と辺の数が同じ、つながったグラフは、「輪が1つと、そこから生えた木」の形です。

- 木の部分：輪に向かう向きに1通りに決まる
- 輪の部分：右回りか左回りの2通り

だから、成分が c 個なら `2^c` 通りです。

Union-Find で、成分ごとの頂点の数と辺の数を数えます。

## 小さい例で確認

入力
```text
3 3
1 2
2 3
3 1
```

出力
```text
2
```

三角形の右回りと左回りです。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


edges = []
for _ in range(M):
    u, v = map(int, input().split())
    edges.append(u)
    parent[find(u)] = find(v)

vertex_count = [0] * (N + 1)
edge_count = [0] * (N + 1)
for v in range(1, N + 1):
    vertex_count[find(v)] += 1
for u in edges:
    edge_count[find(u)] += 1
if vertex_count == edge_count:
    groups = sum(1 for c in vertex_count if c > 0)
    print(pow(2, groups, 998244353))
else:
    print(0)
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 全体で N = M でも、成分ごとに違えば 0 通りです。

## 覚えておきたいこと

「どの頂点からも1本ずつ」は、**輪が1つのグラフ**（頂点の数 = 辺の数）。
