# ABC329 G - Delivery on Tree

[問題ページ](https://atcoder.jp/contests/abc329/tasks/abc329_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：カゴの空きを番号にした木 DP**

## 問題の要約

二分木の上で、カゴを根から出発させ、全部の辺を1往復して根にもどします。M 個のボールを、それぞれ S_j で拾って T_j で降ろします。カゴには K 個までしか入りません。全部運べるような経路は何通りですか（998244353 で割った余り）。

- N ≤ 10^4、K ≤ 1000、M ≤ 2×10^5

## 考え方

経路は、子が2つある頂点ごとに、「どちらの子を先に回るか」で決まります。

### ボールの積み方

ボールは、できるだけ遅く拾い、できるだけ早く降ろします。頂点 v の部分木に入るとき、カゴにあるのは、

- `down[v]` = 外で拾って、部分木の中で降ろすボール
- 部分木とは関係ないボール（x 個）

です。出るときは、`up[v]`（中で拾って、外で降ろすボール）と、x 個があります。

`dp[v][x]` = 関係ないボールを x 個のせて v の部分木に入るとき、うまくいく回り方の数、とします。`x + down[v] ≤ K` と `x + up[v] ≤ K` でなければ 0 です。

### 子が2つのとき

a → b の順に回るとします。b から a へ運ぶボールがあれば、この順番はできません。

- a を回る間の「関係ないボール」：x 個 + （v の外から b へ運ぶボール）
- b を回る間の「関係ないボール」：x 個 + （a から v の外へ運ぶボール）

だから、`dp[a][x + …] × dp[b][x + …]` を足します。b → a も同じです。

x についての計算は、numpy の配列をずらして掛けるだけです。ボールごとの個数は、S と T の**最小共通祖先**（LCA）を使って数えます。

## 小さい例で確認

入力
```text
5 1 1
1 1 2 2
4 3
```

出力
```text
2
```

頂点1では 2 を先に、頂点2ではどちらの順でもよいです。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    MOD = 998244353
    parent = [0, 0] + data[3:2 + N]
    children = [[] for _ in range(N + 1)]
    depth = [0] * (N + 1)
    for v in range(2, N + 1):
        children[parent[v]].append(v)
        depth[v] = depth[parent[v]] + 1
    jump = [parent]
    while (1 << len(jump)) <= N:
        p = jump[-1]
        jump.append([p[p[v]] for v in range(N + 1)])

    def climb(v, k):
        i = 0
        while k:
            if k & 1:
                v = jump[i][v]
            k >>= 1
            i += 1
        return v

    down = [0] * (N + 1)
    up = [0] * (N + 1)
    cross = [0] * (N + 1)  # この部分木から、もう一方の子の部分木へ
    from_top = [0] * (N + 1)  # 親の頂点から、この部分木へ
    to_top = [0] * (N + 1)  # この部分木から、親の頂点へ
    for i in range(2 + N, 2 + N + 2 * M, 2):
        s, t = data[i], data[i + 1]
        a = climb(s, max(0, depth[s] - depth[t]))
        b = climb(t, max(0, depth[t] - depth[s]))
        if a == b:  # 片方がもう片方の先祖
            top = a
            if s == top:
                from_top[climb(t, depth[t] - depth[s] - 1)] += 1
            else:
                to_top[climb(s, depth[s] - depth[t] - 1)] += 1
        else:
            for p in reversed(jump):
                if p[a] != p[b]:
                    a, b = p[a], p[b]
            top = parent[a]
            cross[a] += 1
        up[s] += 1
        up[top] -= 1
        down[t] += 1
        down[top] -= 1
    for v in range(N, 1, -1):
        up[parent[v]] += up[v]
        down[parent[v]] += down[v]

    def shift(f, k):  # f[x + k]（はみ出した分は 0）
        g = np.zeros(K + 1, dtype=np.int64)
        if k <= K:
            g[:K + 1 - k] = f[k:]
        return g

    dp = [None] * (N + 1)
    for v in range(N, 0, -1):
        if len(children[v]) == 0:
            f = np.ones(K + 1, dtype=np.int64)
        elif len(children[v]) == 1:
            f = dp[children[v][0]]
            dp[children[v][0]] = None
        else:
            f = np.zeros(K + 1, dtype=np.int64)
            c, d = children[v]
            for a, b in ((c, d), (d, c)):
                if cross[b] == 0:
                    into = down[b] - cross[a] - from_top[b]  # v の外から b へ
                    out = up[a] - cross[a] - to_top[a]  # a から v の外へ
                    f += shift(dp[a], into) * shift(dp[b], out) % MOD
            f %= MOD
            dp[c] = dp[d] = None
        limit = K - max(up[v], down[v])  # x はここまで
        f[max(0, limit + 1):] = 0
        dp[v] = f
    print(int(dp[1][0]))


main()
```

計算量：O(N K + M log N)

## 間違えやすいところ

- 同じ頂点で、先に降ろしてから拾います。

## 覚えておきたいこと

木の上を1往復する問題は、**「関係ない荷物の量」を番号**にした木 DP。
