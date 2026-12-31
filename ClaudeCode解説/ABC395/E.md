# ABC395 E - Flip Edge

[問題ページ](https://atcoder.jp/contests/abc395/tasks/abc395_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辺が逆向きかどうかも、頂点に入れる**

## 問題の要約

有向グラフで、頂点 1 から N へ行きます。「辺を1本進む（コスト 1）」「全部の辺の向きを逆にする（コスト X）」ができます。最小のコストを求めてください。

- N, M ≤ 2×10^5、X ≤ 10^9

## 考え方

「今いる頂点」と「辺が逆向きかどうか」の組を、1つの頂点と考えます。頂点は 2N 個です。

- 元の向きのとき：辺 u → v で、u から v へ（コスト 1）
- 逆向きのとき：辺 u → v で、v から u へ（コスト 1）
- 同じ頂点の「元の向き」と「逆向き」の間：コスト X

コストが 2 種類あるので、**ダイクストラ法**で最短距離を求めます。答えは、N の2つの状態の小さい方です。

## 小さい例で確認

入力
```text
5 5 5
1 2
4 2
4 3
3 5
1 4
```

出力
```text
3
```

1 → 4 → 3 → 5 です。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, X = data[:3]
    # 頂点 v の元の向きは 2v、逆向きは 2v+1
    graph = [[] for _ in range(2 * N)]
    for u, v in zip(data[3::2], data[4::2]):
        u -= 1
        v -= 1
        graph[2 * u].append(2 * v)
        graph[2 * v + 1].append(2 * u + 1)
    INF = 1 << 60
    dist = [INF] * (2 * N)
    dist[0] = 0
    heap = [(0, 0)]
    while heap:
        d, v = heappop(heap)
        if d > dist[v]:
            continue
        if v >> 1 == N - 1:
            print(d)
            return
        for u in graph[v]:
            if d + 1 < dist[u]:
                dist[u] = d + 1
                heappush(heap, (d + 1, u))
        u = v ^ 1
        if d + X < dist[u]:
            dist[u] = d + X
            heappush(heap, (d + X, u))


main()
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 逆向きにした後は、もう一度コスト X を払うまで、ずっと逆向きです。

## 覚えておきたいこと

全体の様子が変わる操作は、**様子ごとにグラフの写しを作る**。
