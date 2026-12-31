# ABC340 G - Leaf Color

[問題ページ](https://atcoder.jp/contests/abc340/tasks/abc340_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：色ごとに、関係する頂点だけの木を作る**

## 問題の要約

木の頂点が A_i で色分けされています。つながった部分グラフ（頂点の集合）のうち、葉（つながる辺が1本の頂点）の色が全部同じであるものは、何個ありますか（998244353 で割った余り。1頂点だけのものも含む）。

- N ≤ 2×10^5

## 考え方

### 1つの色 c を決める

葉が全部色 c のものを数えます。葉を決めれば、部分グラフは1つに決まります。必要なのは、色 c の頂点と、それらの**最小共通祖先**（LCA）だけです。

色 c の頂点を、深さ優先探索で訪れた順に並べ、隣同士の LCA を加えた頂点だけで、小さい木を作ります（**補助木**、Virtual Tree）。頂点の数は、色 c の頂点の数の2倍以下なので、全部の色を合わせても O(N) です。

### 補助木の DP

`dp[v]` = v を一番上とし、v より下の葉が全部色 c である部分グラフの数（v には、上から辺が来ると考える）。

v の子のうち、いくつかの方向を選びます。

- 選び方の合計：`Π (1 + dp[子])`
- v が色 c でないとき：1つも選ばないと v が葉になってしまうので、1を引く

答えに足すのは、v が本当に一番上になる場合です。

- v が色 c：v だけ、または、どの選び方でもよい（子が1方向なら、v は葉だが色 c なのでよい）→ `Π (1 + dp[子])`
- v が色 c でない：2方向以上選ぶ必要がある → `Π (1 + dp[子]) − 1 − Σ dp[子]`

## 小さい例で確認

入力
```text
3
1 2 1
1 2
2 3
```

出力
```text
4
```

{1}, {2}, {3}, {1, 2, 3} です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    MOD = 998244353
    A = data[1:N + 1]
    graph = [[] for _ in range(N)]
    for i in range(N + 1, len(data), 2):
        u, v = data[i] - 1, data[i + 1] - 1
        graph[u].append(v)
        graph[v].append(u)
    # 頂点を、訪れた順番の番号に直す
    number = [0] * N
    order = []
    up = [0] * N  # 親（新しい番号）
    parent = [-1] * N
    stack = [0]
    while stack:
        v = stack.pop()
        number[v] = len(order)
        if parent[v] >= 0:
            up[number[v]] = number[parent[v]]
        order.append(v)
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                stack.append(u)
    # LCA(a, b) (a < b) = 番号 a+1 〜 b の頂点の、親の番号の最小値
    table = [up]
    k = 1
    while 2 * k <= N:
        t = table[-1]
        table.append([t[i] if t[i] < t[i + k] else t[i + k] for i in range(N - 2 * k + 1)])
        k *= 2

    def lca(a, b):
        if a == b:
            return a
        k = (b - a).bit_length() - 1
        t = table[k]
        x, y = t[a + 1], t[b + 1 - (1 << k)]
        return x if x < y else y

    group = [[] for _ in range(N + 1)]
    color = [0] * N
    for i, v in enumerate(order):
        color[i] = A[v]
        group[A[v]].append(i)
    ans = 0
    for c in range(1, N + 1):
        g = group[c]
        if not g:
            continue
        nodes = set(g)
        for a, b in zip(g, g[1:]):
            nodes.add(lca(a, b))
        nodes = sorted(nodes)
        product = {v: 1 for v in nodes}  # Π (1 + dp[子])
        total = {v: 0 for v in nodes}  # Σ dp[子]
        for i in range(len(nodes) - 1, -1, -1):  # 下から
            v = nodes[i]
            p = product[v]
            if color[v] == c:
                ans += p
                dp = p
            else:
                ans += p - 1 - total[v]
                dp = p - 1
            if i > 0:
                w = lca(nodes[i - 1], v)  # 補助木での親
                product[w] = product[w] * (1 + dp) % MOD
                total[w] += dp
    print(ans % MOD)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 補助木での親は、並べた順で1つ前の頂点との LCA です。

## 覚えておきたいこと

「同じ色の頂点だけ」の木の問題は、色ごとに**補助木**（LCA を加えた小さい木）を作る。
