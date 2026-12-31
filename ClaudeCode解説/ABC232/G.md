# ABC232 G - Modulo Shortest Path

[問題ページ](https://atcoder.jp/contests/abc232/tasks/abc232_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：輪の上を歩く辺に置きかえる**

## 問題の要約

全部の頂点の組 (i, j) に、重み `(A_i + B_j) を M で割った余り` の辺があります。頂点 1 から N への最短距離を求めてください。

- N ≤ 2×10^5

## 考え方

辺が N² 本あるので、そのままではダイクストラ法が使えません。

### B の順に輪を作る

頂点を B の小さい順に、**輪**の形に並べます。輪の上で「次の頂点へ歩く」コストを、B の差とします（最後から最初へは、`M` を足して計算）。

頂点 i から出るとき、

1. 重みが一番小さくなる頂点 j に着く。これは「A_i + B_j が M 以上になる最初の j」（なければ B が最小の頂点）
2. そこから輪を歩けば、`(A_i + B_j) mod M` が大きくなる順に、全部の頂点に行ける

すると、辺は「入る辺」N 本と「歩く辺」N 本だけになり、ダイクストラ法が使えます。

輪を歩いている途中の頂点で止まれば、その頂点に着いたことになり、またそこから新しく出られます。

## 小さい例で確認

入力
```text
3 10
5 2 0
0 9 6
```

出力
```text
1
```

1 → 3 は (5+6) mod 10 = 1 です。

## コード

```python
import sys
from bisect import bisect_left
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A = data[2:2 + N]
    B = data[2 + N:]
    order = sorted(range(N), key=lambda i: B[i])  # B の順に並べた頂点
    values = [B[i] for i in order]

    INF = 10**18
    dist = [INF] * N  # 輪の k 番目に着くための最短距離
    heap = []

    def leave(v, d):
        # 頂点 v から距離 d で出発する
        k = bisect_left(values, M - A[v])
        if k == N:
            k = 0
        d += (A[v] + values[k]) % M
        if d < dist[k]:
            dist[k] = d
            heappush(heap, (d, k))

    leave(0, 0)
    while heap:
        d, k = heappop(heap)
        if d > dist[k]:
            continue
        v = order[k]
        if v == N - 1:
            print(d)
            return
        leave(v, d)
        # 輪の次の頂点へ歩く
        n = k + 1
        if n < N:
            d += values[n] - values[k]
        else:
            n = 0
            d += values[0] + M - values[k]
        if d < dist[n]:
            dist[n] = d
            heappush(heap, (d, n))


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 頂点 1 は「出発した」だけで、輪に「着いた」わけではありません。最初から輪を歩けることにすると、間違えます。

## 覚えておきたいこと

辺が多すぎるときは、**並べ替えて、次へ歩く辺**に置きかえる。
