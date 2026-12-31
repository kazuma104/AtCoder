# ABC073 D - joisino's travel

[問題ページ](https://atcoder.jp/contests/abc073/tasks/abc073_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最短経路 + 順列**

## 問題の要約

N 個の町と道があります。指定された R 個の町を、好きな順番で全部訪れます。最初の町から最後の町までの、移動距離の最小値を求めてください。

- N ≤ 200、R ≤ 8

## 考え方

### ① 町と町の間の最短距離

ワーシャル・フロイド法で、全部の組の最短距離を求めます。N = 200 なら 200³ = 800万回です。

### ② 訪れる順番を全部試す

R は最大8なので、順番は 8! = 40320 通りです。全部試して、最短距離の合計の最小値を取ります。

コードでは、ワーシャル・フロイド法の一番内側を、1行分まとめて計算して速くしています。

## 小さい例で確認

入力
```text
3 3 3
1 2 3
1 2 2
2 3 3
1 3 10
```

出力
```text
5
```

1 → 2 → 3 の順で 2+3 = 5 です。

## コード

```python
import sys
from itertools import permutations
input = sys.stdin.readline

N, M, R = map(int, input().split())
towns = [int(x) - 1 for x in input().split()]
INF = 10**9
dist = [[INF] * N for _ in range(N)]
for i in range(N):
    dist[i][i] = 0
for _ in range(M):
    a, b, c = map(int, input().split())
    dist[a - 1][b - 1] = dist[b - 1][a - 1] = c

for k in range(N):
    row_k = dist[k]
    for i in range(N):
        d = dist[i][k]
        # j をまとめて更新: dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
        dist[i] = [min(x, d + y) for x, y in zip(dist[i], row_k)]

best = INF
for order in permutations(towns):
    total = sum(dist[a][b] for a, b in zip(order, order[1:]))
    best = min(best, total)
print(best)
```

計算量：O(N³ + R! × R)

## 間違えやすいところ

- 最後に出発した町へ戻る必要はありません。

## 覚えておきたいこと

「何か所か回る」は、**先に全部の最短距離を求め、順番を全部試す**。
