# ABC235 Ex - Painting Weighted Graph

[問題ページ](https://atcoder.jp/contests/abc235/tasks/abc235_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つながりの木の上のDP**

## 問題の要約

重み付きのグラフで、「頂点 v と整数 x を選び、重み x 以下の辺だけで行ける頂点を全部赤く塗る」操作を K 回まで行います。赤い頂点の集合は何通りありますか（998244353 で割った余り）。

- N, M ≤ 10^5、K ≤ 500

## 考え方

### 塗れる集合は木の形

1回の操作で塗れるのは、「重み x 以下の辺でつながったかたまり」です。辺を重みの小さい順につないでいくと、かたまりが合わさって大きくなっていきます。これは、**木の形**に表せます（小さいかたまりが子、合わさったものが親）。

### DP

`dp[かたまり][k]` = そのかたまりの中の赤い集合で、最小 k 回の操作が必要なものの数、とします。

- 頂点1つ：`dp = [1, 1]`（塗らない・塗る）
- いくつかのかたまりが合わさるとき：多項式の掛け算で組み合わせる。ただし、「**全部の子が全部赤い**」ときは、まとめて1回で塗れる。だから、子が c 個なら、`dp[c]` から 1 を引いて、`dp[1]` に 1 を足す

### 同じ重みの辺

同じ重みの辺は同時につながるので、同じ重みの辺を全部処理してから、「全部赤い」場合の直しをします。

k は 500 までしか必要ないので、掛け算は全体で O(NK) くらいです。

## 小さい例で確認

入力
```text
3 2 1
1 2 1
2 3 2
```

出力
```text
6
```

空、{1}, {2}, {3}, {1,2}, {1,2,3} の6通りです。

## コード

```python
import sys
import numpy as np
from itertools import groupby

MOD = 998244353


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    edges = sorted(zip(data[5::3], data[3::3], data[4::3]))
    parent = list(range(N + 1))
    dp = [[1, 1] for _ in range(N + 1)]
    children = [1] * (N + 1)  # 今の重みで合わさった子の数

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    def multiply(f, g):
        if len(f) < len(g):
            f, g = g, f
        if len(f) <= 40:  # どちらも短いときは、そのまま計算
            h = [0] * (len(f) + len(g) - 1)
            for j, y in enumerate(g):
                for i, x in enumerate(f):
                    h[i + j] += int(x) * int(y)
            return [x % MOD for x in h[:K + 1]]
        f = np.asarray(f, dtype=np.int64)
        if len(g) <= 16:  # 片方が短いときは、ずらして足す
            h = np.zeros(len(f) + len(g) - 1, dtype=np.int64)
            for j, y in enumerate(g):
                h[j:j + len(f)] += f * int(y) % MOD
            return h[:K + 1] % MOD
        g = np.asarray(g, dtype=np.int64)
        # 桁あふれしないように、15 ビットずつに分ける
        f1, f0, g1, g0 = f >> 15, f & 32767, g >> 15, g & 32767
        high = np.convolve(f1, g1) % MOD
        middle = (np.convolve(f1, g0) + np.convolve(f0, g1)) % MOD
        low = np.convolve(f0, g0)
        h = (high * pow(2, 30, MOD) + middle * 32768 + low) % MOD
        return h[:K + 1]

    for _, group in groupby(edges, key=lambda e: e[0]):
        roots = []
        for _, a, b in group:
            a, b = find(a), find(b)
            if a != b:
                if len(dp[a]) < len(dp[b]):
                    a, b = b, a
                parent[b] = a
                dp[a] = multiply(dp[a], dp[b])
                dp[b] = None
                children[a] += children[b]
                roots.append(a)
        for a in roots:
            if parent[a] == a and children[a] > 1:
                if children[a] <= K:
                    dp[a][children[a]] -= 1  # 全部赤いものは
                dp[a][1] += 1  # 1 回で塗れる
                children[a] = 1

    result = [1]
    for v in range(1, N + 1):
        if parent[v] == v:
            result = multiply(result, dp[v])
    print(int(sum(result[:K + 1])) % MOD)


main()
```

計算量：O(NK)

## 間違えやすいところ

- 同じ重みの辺を1本ずつ別に扱うと、存在しない「途中のかたまり」を数えてしまいます。

## 覚えておきたいこと

「重み x 以下でつながる」かたまりは**木の形**。その上で DP をする。
