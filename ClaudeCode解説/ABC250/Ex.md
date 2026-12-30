# ABC250 Ex - Trespassing Takahashi

[問題ページ](https://atcoder.jp/contests/abc250/tasks/abc250_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番近い家同士をつなぐ**

## 問題の要約

N 地点を M 本の道が結び、地点 1〜K に家があります。続けて移動できるのは、最後に寝てから t 分までで、家では何度でも寝られます。家 x から家 y へ行けるか答えてください（質問は t の小さい順に Q 個）。

- N, M, Q ≤ 2×10^5

## 考え方

### 家だけのグラフにする

それぞれの地点について、**一番近い家** `owner` とその距離 `dist` を求めます。全部の家から同時に始める**ダイクストラ法**で求まります。

道 (a, b, c) を通ると、`owner[a]` と `owner[b]` の家の間を

```
dist[a] + c + dist[b]
```

で移動できます。実は、家同士の移動を考えるとき、**この形の道だけ**を考えれば十分です（途中の地点から一番近い家に寄っても、t を超えることがないため）。

### 質問に答える

t の小さい順に質問が来るので、長さが t 以下の道を順に **Union-Find** でつなぎ、x と y がつながっているかを調べます。

## 小さい例で確認

入力
```text
4 3 2
1 3 1
3 4 2
2 4 1
2
1 2 3
1 2 4
```

出力
```text
No
Yes
```

家1から家2までは 1 + 2 + 1 = 4 分です。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    graph = [[] for _ in range(N + 1)]
    edges = []
    pos = 3
    for _ in range(M):
        a, b, c = data[pos:pos + 3]
        pos += 3
        graph[a].append((b, c))
        graph[b].append((a, c))
        edges.append((a, b, c))

    INF = 10**18
    dist = [INF] * (N + 1)
    owner = [0] * (N + 1)
    heap = []
    for v in range(1, K + 1):
        dist[v] = 0
        owner[v] = v
        heap.append((0, v))
    while heap:
        d, v = heappop(heap)
        if d > dist[v]:
            continue
        for to, c in graph[v]:
            if d + c < dist[to]:
                dist[to] = d + c
                owner[to] = owner[v]
                heappush(heap, (d + c, to))

    roads = sorted((dist[a] + c + dist[b], owner[a], owner[b]) for a, b, c in edges)
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    Q = data[pos]
    pos += 1
    k = 0
    for _ in range(Q):
        x, y, t = data[pos:pos + 3]
        pos += 3
        while k < M and roads[k][0] <= t:
            parent[find(roads[k][1])] = find(roads[k][2])
            k += 1
        print("Yes" if find(x) == find(y) else "No")


main()
```

計算量：O((N + M) log N + Q)

## 間違えやすいところ

- 家の全部の組の距離を求めると、多すぎて間に合いません。

## 覚えておきたいこと

「特別な点同士のつながり」は、**一番近い特別な点で全体を分け**、境目の道だけを使う。
