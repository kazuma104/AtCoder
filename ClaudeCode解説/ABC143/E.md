# ABC143 E - Travel by Car

[問題ページ](https://atcoder.jp/contests/abc143/tasks/abc143_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ワーシャル・フロイド法を2回**

## 問題の要約

N 個の町と道があります。燃料タンクの容量は L で、町で満タンにできます。町 s から t へ行くとき、補給の最小の回数を答えてください。

- N ≤ 300

## 考え方

### 1回目：最短距離

全部の町の間の最短距離を、ワーシャル・フロイド法で求めます。

### 2回目：タンクの本数

最短距離が L 以下の町同士は、**満タン1回分で行けます**。そこで、「距離が L 以下なら、長さ1の辺がある」という新しいグラフを作り、もう一度ワーシャル・フロイド法を行います。

新しいグラフの最短距離は「使うタンクの数」なので、途中の補給は `それ − 1` 回です。

numpy を使うと、内側の2重ループをまとめて計算できるので速くなります。

## 小さい例で確認

入力
```text
3 2 5
1 2 3
2 3 4
2
3 1
1 2
```

出力
```text
1
0
```

3→2 で4、2→1 で3なので、町2で1回補給します。

## コード

```python
import sys
import numpy as np
input = sys.stdin.readline

INF = 10**15


def warshall_floyd(d):
    for k in range(len(d)):
        # k を経由する道と比べる
        d = np.minimum(d, d[:, k:k + 1] + d[k:k + 1, :])
    return d


N, M, L = map(int, input().split())
dist = np.full((N, N), INF, dtype=np.int64)
for _ in range(M):
    a, b, c = map(int, input().split())
    dist[a - 1, b - 1] = dist[b - 1, a - 1] = c
np.fill_diagonal(dist, 0)
dist = warshall_floyd(dist)

tank = np.where(dist <= L, 1, INF)  # 満タン1回で行ける所を結ぶ
np.fill_diagonal(tank, 0)
tank = warshall_floyd(tank).tolist()

for _ in range(int(input())):
    s, t = map(int, input().split())
    count = tank[s - 1][t - 1]
    print(count - 1 if count < INF else -1)
```

計算量：O(N³ + Q)

## 間違えやすいところ

- 答えは「使うタンクの数」より1つ少ないです。最初は満タンだからです。

## 覚えておきたいこと

「満タンで行ける所」を**1本の辺と見て**、もう一度最短距離を求める。
