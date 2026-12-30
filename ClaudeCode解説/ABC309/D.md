# ABC309 D - Add One Edge

[問題ページ](https://atcoder.jp/contests/abc309/tasks/abc309_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：それぞれの側で一番遠い頂点をつなぐ**

## 問題の要約

2つのかたまり（頂点 1〜N_1 と、N_1+1〜N_1+N_2）に分かれたグラフがあります。2つを結ぶ辺を1本足した後の、頂点 1 から頂点 N_1+N_2 への最短距離を、最大でいくつにできますか。

- N_1, N_2 ≤ 1.5×10^5

## 考え方

足した辺 (u, v) は必ず通るので、最短距離は、

```
（1 から u への距離） + 1 + （v から N_1+N_2 への距離）
```

です。2つの部分は別々に最大にできます。

頂点 1 と頂点 `N_1 + N_2` から、それぞれ**幅優先探索**をして、一番遠い頂点までの距離を求め、合計に 1 を足します。

## 小さい例で確認

入力
```text
3 4 6
1 2
2 3
4 5
4 6
1 3
6 7
```

出力
```text
5
```

1 から一番遠いのは距離1、7 から一番遠いのは 5 で距離3です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0] + data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(3, len(data), 2):
        a, b = data[i], data[i + 1]
        graph[a].append(b)
        graph[b].append(a)

    def farthest(s):
        dist = [-1] * (N + 1)
        dist[s] = 0
        queue = [s]
        for v in queue:
            for u in graph[v]:
                if dist[u] < 0:
                    dist[u] = dist[v] + 1
                    queue.append(u)
        return max(dist)

    print(farthest(1) + farthest(N) + 1)


main()
```

計算量：O(N + M)

## 間違えやすいところ

- どのかたまりも、中では全部つながっているので、行けない頂点を気にしなくてよいです。

## 覚えておきたいこと

必ず通る辺があれば、**その前と後を別々に**考えられる。
