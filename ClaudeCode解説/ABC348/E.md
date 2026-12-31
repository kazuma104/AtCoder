# ABC348 E - Minimize Sum of Distances

[問題ページ](https://atcoder.jp/contests/abc348/tasks/abc348_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：根を動かしながら合計を直す**

## 問題の要約

木の頂点に重み C_i があります。頂点 x について `f(x) = Σ_i C_i × （x と i の距離）` とします。f(x) の最小値を求めてください。

- N ≤ 10^5

## 考え方

根を頂点 1 として、f(1) を計算します。

次に、x を隣の子 v に動かすと、

- v の部分木の中の頂点：距離が1**減る**
- それ以外の頂点：距離が1**増える**

ので、v の部分木の重みの合計を `sub[v]`、全体の合計を `all` とすると、

```
f(v) = f(親) − sub[v] + (all − sub[v])
```

です。根から順に、全部の頂点の f が O(1) ずつで求まります（**全方位木 DP**）。

## 小さい例で確認

入力
```text
4
1 2
1 3
2 4
1 1 1 2
```

出力
```text
5
```

f(1) = 6, f(2) = 5, f(3) = 9, f(4) = 6 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        a, b = data[i], data[i + 1]
        graph[a].append(b)
        graph[b].append(a)
    sub = [0] + data[2 * N - 1:]  # 部分木の重みの合計
    total = sum(sub)
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    f = [0] * (N + 1)
    for v in reversed(order[1:]):
        sub[parent[v]] += sub[v]
        f[1] += sub[v]  # v の部分木の全部が、辺（v, 親）を 1 回通る
    for v in order[1:]:
        f[v] = f[parent[v]] + total - 2 * sub[v]
    print(min(f[1:]))


main()
```

計算量：O(N)

## 間違えやすいところ

- 頂点ごとに探索し直すと、O(N²) になります。

## 覚えておきたいこと

「全部の頂点からの距離の合計」は、**根を隣に動かしたときの差**を使う。
