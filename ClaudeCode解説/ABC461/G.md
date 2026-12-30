# ABC461 G - Graph Problem 2026

[問題ページ](https://atcoder.jp/contests/abc461/tasks/abc461_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重みは 0, 半分, 全部だけ。2部グラフのマッチング**

## 問題の要約

N 頂点 M 辺のグラフの頂点に、0〜2026 の整数の重みを付けます。どの辺も、両はしの重みの和が 2026 以下でなければなりません。重みの合計の最大を求めてください。

- N, M ≤ 5×10^4

## 考え方

### 頂点を2つに増やす

頂点 v の重みを `W_v = 1013 × (a_v + b_v)`（a, b は 0 か 1）と、2つに分けてみます。辺 (u, v) について、「a_u と b_v が両方 1 ではない」「b_u と a_v が両方 1 ではない」とすると、`a_u + b_v + b_u + a_v ≤ 2` なので、条件 `W_u + W_v ≤ 2026` を満たします。

逆に、条件を満たすどんな重みも、合計は、この形の最大をこえません。重み W の代わりに、0〜2026 の境目 x を選んで「`a_v = 1 ⇔ W_v > x`、`b_v = 1 ⇔ W_v ≥ 2026 − x`」とすると、どの x でも上の条件を満たし、x を平均すると、もとの合計になるからです。

だから、「a の頂点 N 個と、b の頂点 N 個からなる**二部グラフ**で、辺の両はしを同時に選ばずに、できるだけ多くの頂点を選ぶ」問題になります。

### 最大独立集合

二部グラフの最大独立集合は、`頂点の数 − 最大マッチング` です。答えは、

```
1013 × （2 N − 最大マッチング）
```

最大マッチングは、短い増加道をまとめて見つける**ホップクロフト–カープ**で求めます。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 3
1 2
2 3
1 3
```

出力
```text
3039
```

三角形では、全部 1013 にするのが最大です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 2 * M, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    left = [0] * (N + 1)  # a の頂点の相手
    right = [0] * (N + 1)  # b の頂点の相手
    size = 0
    while True:
        # 幅優先探索で、a の頂点の深さを決める
        depth = [-1] * (N + 1)
        queue = [v for v in range(1, N + 1) if left[v] == 0]
        for v in queue:
            depth[v] = 0
        found = False
        for v in queue:
            for u in graph[v]:
                w = right[u]
                if w == 0:
                    found = True
                elif depth[w] < 0:
                    depth[w] = depth[v] + 1
                    queue.append(w)
        if not found:
            break
        # 深さの順に進む増加道を、重ならないように見つける
        place = [0] * (N + 1)
        for s in range(1, N + 1):
            if left[s]:
                continue
            path = [s]
            while path:
                v = path[-1]
                if place[v] == len(graph[v]):
                    path.pop()
                    continue
                u = graph[v][place[v]]
                place[v] += 1
                w = right[u]
                if w == 0:
                    while path:  # 組を入れかえる
                        v = path.pop()
                        u = graph[v][place[v] - 1]
                        left[v], right[u] = u, v
                    size += 1
                    break
                if depth[w] == depth[v] + 1:
                    path.append(w)
    print(1013 * (2 * N - size))


main()
```

計算量：O(M √N)

## 間違えやすいところ

- 0 と 2026 だけを使うのでは、三角形のような輪で最大になりません。

## 覚えておきたいこと

「両はしの和が決まった数以下」の最大は、**頂点を2つに増やした二部グラフ**のマッチングで解ける（値は 0, 半分, 全部だけでよい）。
