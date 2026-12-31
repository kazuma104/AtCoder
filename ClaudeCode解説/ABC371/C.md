# ABC371 C - Make Isomorphic

[問題ページ](https://atcoder.jp/contests/abc371/tasks/abc371_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：頂点の対応を全部試す**

## 問題の要約

N 頂点のグラフ G と H があります。H の辺 (i, j) を加えたり消したりするのに A_{i,j} 円かかります。H を G と同じ形（番号の付けかえをすれば一致する）にする、最小の金額を求めてください。

- N ≤ 8

## 考え方

G の頂点を、H のどの頂点に対応させるかは、`8!` = 40320 通りです。全部試せます。

対応を決めたら、頂点の組 (i, j)（28 組以下）ごとに、「G に辺があるか」と「H の対応する組に辺があるか」をくらべ、違っていれば、H の方の組の金額を足します。

40320 × 28 ≒ 113万回です。

## 小さい例で確認

入力
```text
3
1
1 2
2
1 2
2 3
5 1
4
```

出力
```text
4
```

H の辺 (2, 3) を消して 4 円、(1, 2) を消して 5 円です。

## コード

```python
from itertools import permutations

N = int(input())


def read_graph():
    edge = [[0] * N for _ in range(N)]
    for _ in range(int(input())):
        a, b = map(int, input().split())
        edge[a - 1][b - 1] = edge[b - 1][a - 1] = 1
    return edge


G = read_graph()
H = read_graph()
A = [[0] * N for _ in range(N)]
for i in range(N - 1):
    for j, a in enumerate(map(int, input().split()), i + 1):
        A[i][j] = A[j][i] = a
best = 10**9
for p in permutations(range(N)):
    cost = 0
    for i in range(N):
        for j in range(i):
            if G[i][j] != H[p[i]][p[j]]:
                cost += A[p[i]][p[j]]
    best = min(best, cost)
print(best)
```

計算量：O(N! × N²)

## 間違えやすいところ

- 金額は H の頂点の番号で決まります。対応させた後の番号を使います。

## 覚えておきたいこと

「同じ形にする」は、N が小さければ、**番号の対応を全部試す**。
