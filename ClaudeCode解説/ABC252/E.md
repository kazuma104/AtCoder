# ABC252 E - Road Reduction

[問題ページ](https://atcoder.jp/contests/abc252/tasks/abc252_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最短経路の木**

## 問題の要約

つながったグラフから N−1 本の道を残し、都市 1 から全部の都市への距離の合計を最小にしてください。残す道の番号を答えます。

- N, M ≤ 2×10^5

## 考え方

残した道だけで測った距離は、もとのグラフの**最短距離**より短くなることはありません。だから、全部の都市への最短経路をそのまま残せるなら、それが一番良いです。

**ダイクストラ法**で最短距離を求めるとき、それぞれの都市に「最後にどの道で着いたか」を記録します。この N−1 本の道は、都市 1 を根とする木（**最短経路木**）になります。

## 小さい例で確認

入力
```text
3 3
1 2 1
2 3 2
1 3 10
```

出力
```text
1 2
```

3 へは 2 を通る方が近いです。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for i in range(1, M + 1):
    a, b, c = map(int, input().split())
    graph[a].append((b, c, i))
    graph[b].append((a, c, i))

INF = 10**18
dist = [INF] * (N + 1)
road = [0] * (N + 1)  # 最後に通った道の番号
dist[1] = 0
heap = [(0, 1)]
while heap:
    d, v = heappop(heap)
    if d > dist[v]:
        continue
    for to, c, i in graph[v]:
        if d + c < dist[to]:
            dist[to] = d + c
            road[to] = i
            heappush(heap, (d + c, to))
print(*road[2:])
```

計算量：O(M log N)

## 間違えやすいところ

- 最小全域木（道の長さの合計が最小）とは違います。

## 覚えておきたいこと

全部の頂点への最短経路は、まとめて**1つの木**にできる。
