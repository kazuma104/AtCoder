# ABC364 G - Last Major City

[問題ページ](https://atcoder.jp/contests/abc364/tasks/abc364_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：主要な頂点の集合ごとに、つなぐ最小の重みを求める**

## 問題の要約

重みつきのグラフで、頂点 1〜K−1 と、もう1つの頂点 i を全部つなぐ辺の、重みの合計の最小を、i = K〜N について求めてください。

- N ≤ 4000、M ≤ 8000、K ≤ 10

## 考え方

**シュタイナー木**という問題です。

`dp[S][v]` = 主要な頂点の集合 S と、頂点 v を、全部つなぐ重みの最小とします。

1. **v で2つに分ける**：S を A と B に分けて、`dp[A][v] + dp[B][v]`
2. **v から1本のばす**：辺 (v, u) を使って、`dp[S][u] ≤ dp[S][v] + 重み`

1 は、S の部分集合を全部試します（全部で `3^9 ÷ 2 × 4000` ≒ 4000万回）。

2 は、1 の結果を始まりの距離とした**ダイクストラ法**です。集合の数 `2^9` = 512 回だけ行います。

S の小さい順に計算し、答えは、`dp[全部の主要な頂点][i]` です。

ダイクストラ法のキューには、`距離 × 4096 + 頂点` という1つの整数を入れて、速くします。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 5 3
1 2 4
1 3 3
2 3 1
2 4 5
3 4 1
```

出力
```text
4
5
```

i = 3 なら 1−3 と 2−3 で 4、i = 4 ならさらに 3−4 で 5 です。

## コード

```python
import sys
from heapq import heapify, heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    graph = [[] for _ in range(N)]
    for i in range(3, 3 + 3 * M, 3):
        a, b, c = data[i] - 1, data[i + 1] - 1, data[i + 2]
        graph[a].append((b, c))
        graph[b].append((a, c))
    INF = 1 << 50
    full = (1 << K - 1) - 1
    dp = [None] * (full + 1)
    for S in range(1, full + 1):
        dist = [INF] * N
        if S & S - 1 == 0:
            dist[S.bit_length() - 1] = 0
        # 2 つに分ける
        A = S - 1 & S
        while A * 2 >= S or A:
            B = S ^ A
            if A < B:
                break
            x, y = dp[A], dp[B]
            for v in range(N):
                d = x[v] + y[v]
                if d < dist[v]:
                    dist[v] = d
            A = A - 1 & S
        # ダイクストラ法
        heap = [d << 12 | v for v, d in enumerate(dist) if d < INF]
        heapify(heap)
        while heap:
            x = heappop(heap)
            v, d = x & 4095, x >> 12
            if d > dist[v]:
                continue
            for u, c in graph[v]:
                nd = d + c
                if nd < dist[u]:
                    dist[u] = nd
                    heappush(heap, nd << 12 | u)
        dp[S] = dist
    print("\n".join(map(str, dp[full][K - 1:])))


main()
```

計算量：O(3^K N + 2^K M log N)

## 間違えやすいところ

- 最短の道を1つずつつなぐだけでは、最小にならないことがあります。

## 覚えておきたいこと

いくつかの頂点をつなぐ最小の重みは、**シュタイナー木**（集合を分ける DP + ダイクストラ法）。
