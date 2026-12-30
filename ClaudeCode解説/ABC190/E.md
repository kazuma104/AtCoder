# ABC190 E - Magical Ornament

[問題ページ](https://atcoder.jp/contests/abc190/tasks/abc190_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：BFS + 順番のDP**

## 問題の要約

魔法石を一列に並べます。隣り合ってよい組は決まっています。K 種類の石 C_1〜C_K を全部含む列の、最小の個数を求めてください（無理なら −1）。

- N, M ≤ 10^5、K ≤ 17

## 考え方

石を頂点、隣り合える組を辺とするグラフを考えます。列は、グラフの上を歩いた道です。

### 1. 大事な石同士の距離

C の石それぞれから**幅優先探索**を行い、C の石同士の最短の距離を求めます（17回）。

### 2. まわる順番を決める

どの順番で C の石をまわるかを、集合の DP で決めます。

`dp[集まった石の集合][最後の石]` = 列の最小の個数

- 1個目：`dp[{i}][i] = 1`
- 次に石 j へ：`dp[S と j][j] = dp[S][i] + 距離(i, j)`

集合に入っている石の数が同じものを、numpy でまとめて計算します。

## 小さい例で確認

入力
```text
4 3
1 4
2 4
3 4
3
1 2 3
```

出力
```text
5
```

1, 4, 2, 4, 3 の5個です。

## コード

```python
import sys
import numpy as np
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)
K = int(input())
C = list(map(int, input().split()))

INF = 10**9
cost = np.full((K, K), INF, dtype=np.int64)
for i, start in enumerate(C):
    dist = [INF] * (N + 1)
    dist[start] = 0
    queue = [start]
    for v in queue:
        d = dist[v] + 1
        for to in graph[v]:
            if dist[to] == INF:
                dist[to] = d
                queue.append(to)
    cost[i] = [dist[c] for c in C]

dp = np.full((1 << K, K), INF, dtype=np.int64)
for i in range(K):
    dp[1 << i, i] = 1
masks = np.arange(1 << K)
size = sum((masks >> i) & 1 for i in range(K))
for k in range(2, K + 1):
    group = masks[size == k]
    for j in range(K):
        s = group[(group >> j) & 1 == 1]  # 最後に j を加えた集合
        dp[s, j] = (dp[s ^ (1 << j)] + cost[:, j]).min(axis=1)
best = int(dp[-1].min())
print(best if best < INF else -1)
```

計算量：O(K(N + M) + 2^K × K²)

## 間違えやすいところ

- 同じ石を何度使ってもよいので、最短の距離だけを考えれば大丈夫です。

## 覚えておきたいこと

大事な点が少ないときは、**大事な点同士の距離だけ**を取り出して順番を決める。
