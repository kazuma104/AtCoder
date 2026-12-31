# ABC301 E - Pac-Takahashi

[問題ページ](https://atcoder.jp/contests/abc301/tasks/abc301_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：お菓子の間の距離を求めて、ビット DP**

## 問題の要約

迷路に、スタート、ゴールと、18個以下のお菓子があります。T 回以下の移動でゴールに着くとき、通れるお菓子の個数の最大値を求めてください（着けなければ −1）。

- H, W ≤ 300

## 考え方

### 1. 距離を求める

大事な場所は、スタート、ゴール、お菓子だけ（多くて20か所）です。スタートと、それぞれのお菓子から**幅優先探索**をして、おたがいの距離を求めます。

### 2. 回る順番を決める

`dp[集合][最後のお菓子]` = その集合のお菓子を全部取り、最後のお菓子にいるときの、最小の移動回数、とします（**ビット DP**）。

```
dp[集合][j] = min_i ( dp[集合 − j][i] + 距離(i, j) )
```

最後に、ゴールまでの距離を足して T 以下になるものの中で、集合の大きさの最大が答えです。

`2^18 × 18 × 18` = 約8500万回なので、「お菓子の個数が同じ集合」をまとめて、numpy で計算します。

## 小さい例で確認

入力
```text
3 3 5
S.G
o#o
.#.
```

出力
```text
1
```

左下のお菓子を取ると、1 + 1 + 2 = 4 回です。両方だと6回かかります。

## コード

```python
import sys
import numpy as np


def main():
    H, W, T = map(int, input().split())
    w = W + 2  # まわりを壁で囲む
    grid = "#" * w + "".join("#" + sys.stdin.readline().strip() + "#" for _ in range(H)) + "#" * w
    start, goal = grid.index("S"), grid.index("G")
    sweets = [i for i, c in enumerate(grid) if c == "o"]
    K = len(sweets)
    INF = 10**9

    def bfs(s):
        dist = [INF] * len(grid)
        dist[s] = 0
        queue = [s]
        for v in queue:
            d = dist[v] + 1
            for u in (v + 1, v - 1, v + w, v - w):
                if grid[u] != "#" and d < dist[u]:
                    dist[u] = d
                    queue.append(u)
        return dist

    first = bfs(start)
    if first[goal] > T:
        print(-1)
        return
    if K == 0:
        print(0)
        return
    d = np.zeros((K, K), dtype=np.int64)
    last = np.zeros(K, dtype=np.int64)
    for i, s in enumerate(sweets):
        dist = bfs(s)
        d[i] = [dist[t] for t in sweets]
        last[i] = dist[goal]
    dp = np.full((1 << K, K), INF, dtype=np.int64)
    for i, s in enumerate(sweets):
        dp[1 << i, i] = first[s]
    masks = np.arange(1 << K)
    size = sum(masks >> i & 1 for i in range(K))
    for k in range(2, K + 1):  # お菓子が k 個の集合
        group = masks[size == k]
        for j in range(K):
            m = group[group >> j & 1 == 1]
            dp[m, j] = (dp[m ^ (1 << j)] + d[:, j]).min(axis=1)
    ok = (dp + last).min(axis=1) <= T
    print(int(size[ok].max()) if ok.any() else 0)


main()
```

計算量：O(K × HW + 2^K K²)

## 間違えやすいところ

- お菓子のマスも、普通に通りぬけられます。

## 覚えておきたいこと

「いくつかの場所を回る」問題は、**場所の間の距離を先に求めて、ビット DP**。
