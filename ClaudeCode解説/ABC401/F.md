# ABC401 F - Add One Edge 3

[問題ページ](https://atcoder.jp/contests/abc401/tasks/abc401_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つなぐ辺を通る場合と、通らない場合**

## 問題の要約

2つの木 1, 2 があります。木 1 の頂点 i と木 2 の頂点 j を辺でつないだ木の直径を f(i, j) とします。全部の i, j について合計してください。

- N_1, N_2 ≤ 2×10^5

## 考え方

つないだ木で一番長い道は、次のどれかです。

- 木 1 の中だけ：木 1 の直径 D_1
- 木 2 の中だけ：D_2
- 新しい辺を通る：`a_i + 1 + b_j`。a_i は、i から木 1 の中で一番遠い頂点までの距離

だから、`f(i, j) = max(D, a_i + b_j + 1)`（D = D_1 と D_2 の大きい方）です。

### 一番遠い頂点までの距離

木では、どの頂点からも、一番遠いのは**直径の両はしのどちらか**です。だから、幅優先探索を3回すれば、全部の a_i が求まります。

### 合計

b を小さい順に並べます。i ごとに、`a_i + b_j + 1 > D` となる b_j は後ろの方に並ぶので、**二分探索**と**累積和**で合計が求まります。

## 小さい例で確認

入力
```text
3
1 3
2 3
3
1 2
1 3
```

出力
```text
39
```

どちらも真ん中のある長さ 2 の道です。はし同士をつなぐと 2 + 2 + 1 = 5 になります。

## コード

```python
import sys
from bisect import bisect_left
from itertools import accumulate


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))

    def farthest(N, edges):  # 頂点ごとの、一番遠い頂点までの距離
        graph = [[] for _ in range(N + 1)]
        for u, v in zip(edges[::2], edges[1::2]):
            graph[u].append(v)
            graph[v].append(u)

        def bfs(s):
            dist = [-1] * (N + 1)
            dist[s] = 0
            queue = [s]
            for v in queue:
                for u in graph[v]:
                    if dist[u] < 0:
                        dist[u] = dist[v] + 1
                        queue.append(u)
            return dist, queue[-1]

        _, s = bfs(1)
        one, t = bfs(s)
        two, _ = bfs(t)
        return [max(x, y) for x, y in zip(one[1:], two[1:])]

    N1 = data[0]
    a = farthest(N1, data[1:2 * N1 - 1])
    N2 = data[2 * N1 - 1]
    b = sorted(farthest(N2, data[2 * N1:]))
    D = max(max(a), max(b))
    total = [0] + list(accumulate(b))
    ans = 0
    for x in a:
        k = bisect_left(b, D - x - 1)  # b[k] 以後は、新しい辺を通る方が長いか同じ
        ans += D * k + total[N2] - total[k] + (x + 1) * (N2 - k)
    print(ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 頂点が1つの木では、直径は 0 です。

## 覚えておきたいこと

木をつないだ直径は、**元の直径と、つなぎ目からの一番遠い距離**だけで決まる。
