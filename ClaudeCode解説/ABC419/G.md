# ABC419 G - Count Simple Paths 2

[問題ページ](https://atcoder.jp/contests/abc419/tasks/abc419_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：枝と一本道をまとめて、小さいグラフで全部試す**

## 問題の要約

N 頂点 M 辺のつながったグラフで、頂点 1 から N への、同じ頂点を通らない道の個数を、辺の数 k = 1〜N−1 ごとに求めてください。

- N ≤ 2×10^5、M ≤ N + 20

## 考え方

辺の数が N − 1 本なら木で、道は1つだけです。この問題では、木より多くても 21 本しか多くありません。だから、**ほとんどの頂点は、枝か一本道の途中**です。

### グラフを小さくする

1. 次数 1 の頂点（1 と N 以外）は、行き止まりなので、取り除く。くり返す
2. 次数 2 の頂点（1 と N 以外）は、一本道の途中なので、両側の辺を1本にまとめ、長さを足す

残った頂点は、次数 3 以上（1 と N を除く）なので、数えると頂点は 40 個くらい、辺は 60 本くらいです。同じ2点の間に何本も辺ができることもありますが、別々の辺として扱います。

### 全部試す

小さくなったグラフで、1 から N への道を**深さ優先探索**で全部試し、長さごとに数えます。道の選び方は、多くても `2^21` = 200万通りくらいです。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 5
1 2
1 3
2 3
2 4
3 4
```

出力
```text
0 2 2
```

1-2-4, 1-3-4 と、1-2-3-4, 1-3-2-4 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    near = [{} for _ in range(N + 1)]  # 辺の番号 -> 相手
    length = [1] * M
    for i in range(M):
        u, v = data[2 + 2 * i], data[3 + 2 * i]
        near[u][i] = v
        near[v][i] = u
    # 次数 1 の頂点を取り除く
    stack = [v for v in range(2, N) if len(near[v]) == 1]
    while stack:
        v = stack.pop()
        if len(near[v]) != 1:
            continue
        i, u = near[v].popitem()
        del near[u][i]
        if len(near[u]) == 1 and 1 < u < N:
            stack.append(u)
    # 次数 2 の頂点をまとめる
    for v in range(2, N):
        if len(near[v]) == 2:
            (i, a), (j, b) = near[v].items()
            if i == j or a == v or b == v:
                continue
            near[v] = {}
            del near[a][i]
            del near[b][j]
            if a != b:  # a = b なら、もどってくるだけの輪なので、使わない
                length[i] += length[j]
                near[a][i] = b
                near[b][i] = a
    names = [v for v in range(1, N + 1) if near[v] or v == 1 or v == N]
    number = {v: k for k, v in enumerate(names)}
    graph = [[(number[u], length[i]) for i, u in near[v].items()] for v in names]
    goal = number[N]
    ans = [0] * N
    seen = [False] * len(names)

    def dfs(v, d):
        if v == goal:
            ans[d] += 1
            return
        seen[v] = True
        for u, w in graph[v]:
            if not seen[u]:
                dfs(u, d + w)
        seen[v] = False

    dfs(0, 0)
    print(*ans[1:])


main()
```

計算量：O(N + M + 小さいグラフの道の探索)

## 間違えやすいところ

- まとめた後で、輪だけの部分が残ることがあります。もどってくるだけの辺は、消します。

## 覚えておきたいこと

「辺が、木より少しだけ多い」グラフは、**次数 1 と 2 の頂点をまとめて小さくする**。
