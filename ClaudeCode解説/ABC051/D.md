# ABC051 D - Candidates of No Shortest Paths

[問題ページ](https://atcoder.jp/contests/abc051/tasks/abc051_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ワーシャル・フロイド法**

## 問題の要約

重みつきの連結なグラフがあります。どの2点間の、どの最短経路にも使われない辺は何本ありますか。

- N ≤ 100、M ≤ 1000

## 考え方

まず、全部の2点間の最短距離をワーシャル・フロイド法で求めます。

辺 (a, b, c) が最短経路に使われるかどうかは、**a から b への最短距離**だけで分かります。

- 最短距離が c と同じ → a から b への最短経路として、この辺が使われる
- 最短距離が c より小さい → この辺を通るより近い道があるので、どの最短経路でも使われない

だから、`最短距離 < c` となる辺の数を数えます。

## 小さい例で確認

入力
```text
3 3
1 2 1
1 3 1
2 3 3
```

出力
```text
1
```

2 から 3 へは、1 を通ると 2 で行けます。長さ3の辺は使われません。

## コード

```python
N, M = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(M)]

INF = 10**9
dist = [[INF] * (N + 1) for _ in range(N + 1)]
for i in range(1, N + 1):
    dist[i][i] = 0
for a, b, c in edges:
    dist[a][b] = dist[b][a] = c

for k in range(1, N + 1):
    for i in range(1, N + 1):
        for j in range(1, N + 1):
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

print(sum(1 for a, b, c in edges if dist[a][b] < c))
```

計算量：O(N³ + M)

## 間違えやすいところ

- 距離が等しい場合は「使われる」と数えます。最短経路が複数あってもよいからです。

## 覚えておきたいこと

「辺が最短経路に使われるか」は、**辺の両端の最短距離と、辺の長さ**を比べる。
