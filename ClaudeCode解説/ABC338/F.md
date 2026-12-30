# ABC338 F - Negative Traveling Salesman

[問題ページ](https://atcoder.jp/contests/abc338/tasks/abc338_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部の頂点間の最短距離 + 巡回セールスマン**

## 問題の要約

重み付きの有向グラフ（重みはマイナスもあるが、負の閉路はない）で、全部の頂点を1度以上通る道の、重みの合計の最小値を求めてください（なければ No）。

- N ≤ 20

## 考え方

同じ頂点や辺を何度通ってもよいので、「初めて訪れる順番」だけを決めれば、その間は**最短の道**で進めばよいです。

1. 全部の頂点の組の最短距離を、**ワーシャル・フロイド法**で求める（マイナスの重みでも使える）
2. `dp[S][v]` = 集合 S の頂点を訪れて、今 v にいるときの、重みの合計の最小
3. 次の頂点 u へ、`dp[S][v] + dist[v][u]` で進む

これは、**巡回セールスマン問題**のビット DP です。どの頂点から始めてもよいので、最初は、全部の `dp[{v}][v]` を 0 とします。

計算は `2^20 × 20 × 20` で約4億回になるので、numpy で、「新しく加える頂点 u」ごとにまとめて計算します。集合を、訪れた個数の少ない順ではなく、一番上のビットごとに分けると、順番が正しく守れます。

## 小さい例で確認

入力
```text
3 4
1 2 5
2 1 -3
2 3 -4
3 1 100
```

出力
```text
-2
```

2 → 1 → 2 → 3 で、−3 + 5 − 4 = −2 です。

## コード

```python
import sys
import numpy as np

data = list(map(int, sys.stdin.buffer.read().split()))
N, M = data[0], data[1]
INF = 10**9
dist = np.full((N, N), INF, dtype=np.int32)
for i in range(N):
    dist[i, i] = 0
for i in range(2, 2 + 3 * M, 3):
    dist[data[i] - 1, data[i + 1] - 1] = data[i + 2]
for k in range(N):
    new = dist[:, k:k + 1] + dist[k:k + 1, :]
    # 行けないところを通るものは、行けないままにする
    new[(dist[:, k] >= INF // 2), :] = INF
    new[:, (dist[k, :] >= INF // 2)] = INF
    dist = np.minimum(dist, new)

full = 1 << N
LIMIT = INF // 2
# dp[v][S]。S を小さい個数の順にまとめて計算する
size = np.zeros(full, dtype=np.int8)
for i in range(N):
    size[1 << i:2 << i] = size[:1 << i] + 1
order = np.argsort(size, kind="stable")
border = np.searchsorted(size[order], np.arange(N + 2))
dp = np.full((full, N), INF, dtype=np.int32)
for v in range(N):
    dp[1 << v, v] = 0
for k in range(1, N):
    S = order[border[k]:border[k + 1]]
    now = dp[S]
    for u in range(N):
        ok = (S >> u & 1) == 0
        source = now[ok]
        best = (np.minimum(source, LIMIT) + dist[:, u]).min(axis=1)
        best[best >= LIMIT // 2] = INF
        dp[S[ok] | 1 << u, u] = best
ans = int(dp[full - 1].min())
print(ans if ans < LIMIT // 2 else "No")
```

計算量：O(N³ + 2^N N²)

## 間違えやすいところ

- 「行けない」を表す大きな数に、マイナスの重みを足した値を、行けるものとまちがえないようにします。

## 覚えておきたいこと

「全部を1度以上通る」は、**最短距離を先に求めて**、訪れる順番のビット DP。
