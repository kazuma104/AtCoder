# ABC192 E - Train

[問題ページ](https://atcoder.jp/contests/abc192/tasks/abc192_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：待ち時間のあるダイクストラ**

## 問題の要約

N 個の都市と M 本の鉄道があります。鉄道 i は、時刻が K_i の倍数のときに発車し、T_i 時間かかります。都市 X から Y に着く最も早い時刻を求めてください（無理なら −1）。

- N, M ≤ 10^5

## 考え方

**ダイクストラ法**で、早く着ける都市から順に決めていきます。

普通と違うのは、発車まで待つことがある点です。時刻 t に駅に着いたとき、次に発車するのは「t 以上の、最小の K の倍数」です。

```
発車 = (t を K で割って切り上げ) × K
到着 = 発車 + T
```

早く着いて損をすることはない（待てばよい）ので、ダイクストラ法がそのまま使えます。

## 小さい例で確認

入力
```text
3 2 1 3
1 2 3 4
2 3 5 2
```

出力
```text
9
```

時刻3に都市2へ着き、時刻4に発車、9に着きます。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M, X, Y = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b, t, k = map(int, input().split())
    graph[a].append((b, t, k))
    graph[b].append((a, t, k))

INF = 10**18
dist = [INF] * (N + 1)
dist[X] = 0
heap = [(0, X)]
while heap:
    d, v = heappop(heap)
    if d > dist[v]:
        continue
    for to, t, k in graph[v]:
        arrive = (d + k - 1) // k * k + t
        if arrive < dist[to]:
            dist[to] = arrive
            heappush(heap, (arrive, to))
print(dist[Y] if dist[Y] < INF else -1)
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 着いた時刻がちょうど K の倍数なら、待たずに乗れます。

## 覚えておきたいこと

「早く着けば損をしない」なら、待ち時間があっても**ダイクストラ法**が使える。
