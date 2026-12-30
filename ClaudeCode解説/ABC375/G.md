# ABC375 G - Road Blocked 2

[問題ページ](https://atcoder.jp/contests/abc375/tasks/abc375_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最短の道の辺を、距離の区間として並べる**

## 問題の要約

都市 1 から N への最短距離が、道路 i を使えなくしたときに変わるかどうかを、全部の i について答えてください。

- N, M ≤ 2×10^5

## 考え方

### 最短の道で使える辺

都市 1 からの距離 `d` と、N からの距離 `e` を、ダイクストラ法で求めます。辺 (a, b, c) が最短の道に使えるのは、`d[a] + c + e[b] = 最短距離` のとき（またはその逆向き）です。

### 必ず使うか

最短の道を進むと、距離は 0 から最短距離 D まで、すき間なく増えます。使える辺 (a, b) を、数直線上の区間 `[d[a], d[b]]` と考えると、どの最短の道も、区間を並べて [0, D] をちょうどおおっています。

だから、ある辺の区間と重なる別の辺が1本もなければ、どの最短の道もその辺を通ります。つまり、答えは `Yes` です。重なる辺があれば、その辺を通る道は、元の辺を通らない（同時に2か所にはいられない）ので、`No` です。

区間を左はしの順に並べ、「前の区間の右はしの最大」と「次の区間の左はし」を見れば、重なりが分かります。

## 小さい例で確認

入力
```text
3 3
1 2 5
1 3 10
2 3 6
```

出力
```text
No
Yes
No
```

最短は 1−3 の 10 だけです。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A, B, C = data[2::3], data[3::3], data[4::3]
    graph = [[] for _ in range(N + 1)]
    for a, b, c in zip(A, B, C):
        graph[a].append((b, c))
        graph[b].append((a, c))
    INF = 1 << 60

    def dijkstra(s):
        dist = [INF] * (N + 1)
        dist[s] = 0
        heap = [(0, s)]
        while heap:
            d, v = heappop(heap)
            if d > dist[v]:
                continue
            for u, c in graph[v]:
                if d + c < dist[u]:
                    dist[u] = d + c
                    heappush(heap, (d + c, u))
        return dist

    d, e = dijkstra(1), dijkstra(N)
    D = d[N]
    used = []  # (左はし, 右はし, 辺の番号)
    for i in range(M):
        a, b, c = A[i], B[i], C[i]
        if d[a] + c + e[b] == D:
            used.append((d[a], d[b], i))
        elif d[b] + c + e[a] == D:
            used.append((d[b], d[a], i))
    used.sort()
    ans = ["No"] * M
    right = 0  # 前の区間の右はしの最大
    for k, (l, r, i) in enumerate(used):
        if right <= l and (k + 1 == len(used) or used[k + 1][0] >= r):
            ans[i] = "Yes"
        right = max(right, r)
    print("\n".join(ans))


main()
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 最短の道の本数を数えて、余りでくらべる方法は、余りがたまたま一致すると間違えます。

## 覚えておきたいこと

最短の道の辺は、**距離の区間**と見る。重なりのない区間は、必ず通る辺。
