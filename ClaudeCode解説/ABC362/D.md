# ABC362 D - Shortest Path 3

[問題ページ](https://atcoder.jp/contests/abc362/tasks/abc362_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：頂点の重みを、入ってくる辺に足す**

## 問題の要約

頂点にも辺にも重みがあるグラフで、頂点 1 からそれぞれの頂点までの、重みの合計（両はしの頂点も含む）の最小を求めてください。

- N, M ≤ 2×10^5

## 考え方

頂点 u に入るたびに A_u を払うので、「辺 v → u の長さ」を `B + A_u` と考えれば、普通の最短距離になります。最初の頂点の A_1 だけ、始めに足しておきます。

あとは**ダイクストラ法**です。

## 小さい例で確認

入力
```text
3 3
1 2 3
1 2 1
1 3 6
2 3 2
```

出力
```text
4 9
```

頂点 3 へは、1 + 1 + 2 + 2 + 3 = 9 です。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M = map(int, input().split())
A = [0] + list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v, b = map(int, input().split())
    graph[u].append((v, b))
    graph[v].append((u, b))
INF = 1 << 60
dist = [INF] * (N + 1)
dist[1] = A[1]
heap = [(A[1], 1)]
while heap:
    d, v = heappop(heap)
    if d > dist[v]:
        continue
    for u, b in graph[v]:
        nd = d + b + A[u]
        if nd < dist[u]:
            dist[u] = nd
            heappush(heap, (nd, u))
print(*dist[2:])
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 頂点 1 の重みも合計に入ります。

## 覚えておきたいこと

頂点の重みは、**その頂点に入る辺の重みに足す**。
