# ABC428 E - Farthest Vertex

[問題ページ](https://atcoder.jp/contests/abc428/tasks/abc428_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番遠いのは、直径の両はしのどちらか**

## 問題の要約

木の頂点ごとに、一番遠い頂点の番号（いくつかあるときは一番大きい番号）を求めてください。

- N ≤ 5×10^5

## 考え方

木では、どの頂点からも、一番遠い頂点は**直径の両はしのどちらか**です。

同じ距離の頂点がいくつかあるときのために、「距離が同じなら、番号が大きい方を遠いと考える」ことにします。これは、頂点 i に、とても短い長さ `i × ε` の枝を付けて、その先まで測るのと同じです。だから、直径の性質は、そのまま成り立ちます。

1. 頂点 1 から一番遠い頂点（同じなら番号が大きいもの）を u とする
2. u から一番遠い頂点（同じく）を v とする
3. 頂点ごとに、u と v のうち、(距離, 番号) が大きい方が答え

**幅優先探索**を3回行います。

## 小さい例で確認

入力
```text
5
1 2
2 3
2 4
1 5
```

出力
```text
4
5
5
5
4
```

2 からは 5 だけが距離 2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for a, b in zip(data[1::2], data[2::2]):
        graph[a].append(b)
        graph[b].append(a)

    def bfs(s):
        dist = [-1] * (N + 1)
        dist[s] = 0
        queue = [s]
        for v in queue:
            d = dist[v] + 1
            for u in graph[v]:
                if dist[u] < 0:
                    dist[u] = d
                    queue.append(u)
        far = dist[queue[-1]]
        i = N
        while dist[i] != far:  # 同じ距離なら、番号が一番大きいもの
            i -= 1
        return dist, i

    _, u = bfs(1)
    du, v = bfs(u)
    dv, _ = bfs(v)
    if u < v:
        u, v, du, dv = v, u, dv, du  # u の番号の方を大きくする
    print("\n".join([str(u if a >= b else v) for a, b in zip(du[1:], dv[1:])]))


main()
```

計算量：O(N)

## 間違えやすいところ

- 直径の両はしを選ぶときにも、番号の大きい方を選びます。

## 覚えておきたいこと

木の一番遠い頂点は**直径の両はし**。同じ距離のときの決まりは、「短い枝を付ける」と考えると、そのまま使える。
