# ABC463 E - Roads and Gates

[問題ページ](https://atcoder.jp/contests/abc463/tasks/abc463_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部のゲートを、1つの中継点につなぐ**

## 問題の要約

N 個の都市と M 本の道路（T_i 分）があります。また、どの都市 i から j へも、ワープで `X_i + X_j + Y` 分で行けます。都市 1 からほかの全部の都市への、最短の時間を求めてください。

- N, M ≤ 2×10^5

## 考え方

ワープを全部の組で辺にすると、N² 本になります。そこで、**中継点**を1つ作ります。

- 都市 i から中継点へ：`X_i + Y` 分
- 中継点から都市 j へ：`X_j` 分

これで、i から j へのワープが、ちょうど `X_i + X_j + Y` 分になります。辺は 2N 本増えるだけです。

あとは、都市 1 から**ダイクストラ法**で最短の時間を求めます。

## 小さい例で確認

入力
```text
3 1 1
1 2 10
2 3 9
```

出力
```text
6 12
```

都市 2 へは、ワープで 2 + 3 + 1 = 6 分です。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Y = data[0], data[1], data[2]
    graph = [[] for _ in range(N + 1)]  # 0 が中継点
    for i in range(3, 3 + 3 * M, 3):
        u, v, t = data[i], data[i + 1], data[i + 2]
        graph[u].append((v, t))
        graph[v].append((u, t))
    for i, x in enumerate(data[3 + 3 * M:], 1):
        graph[i].append((0, x + Y))
        graph[0].append((i, x))
    INF = 1 << 60
    dist = [INF] * (N + 1)
    dist[1] = 0
    heap = [(0, 1)]
    while heap:
        d, v = heappop(heap)
        if d > dist[v]:
            continue
        for u, t in graph[v]:
            if d + t < dist[u]:
                dist[u] = d + t
                heappush(heap, (d + t, u))
    print(*dist[2:])


main()
```

計算量：O((N + M) log N)

## 間違えやすいところ

- Y は、行きか帰りの片方だけに足します。両方に足すと 2 回分になります。

## 覚えておきたいこと

「どこからどこへも、出発の値 + 到着の値」の移動は、**中継点**を作れば辺が N 本で済む。
