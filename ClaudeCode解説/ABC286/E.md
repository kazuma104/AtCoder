# ABC286 E - Souvenir

[問題ページ](https://atcoder.jp/contests/abc286/tasks/abc286_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2つの値を1つの数にまとめる**

## 問題の要約

N 個の都市と、一方通行の直行便があります。都市 S から T へ、**便の数が最小**で、その中で**お土産の価値の合計が最大**の行き方をします。Q 個の (S, T) について、便の数と価値の合計を答えてください。

- N ≤ 300

## 考え方

全部の都市の組について求めるので、**ワーシャル・フロイド法**を使います。

くらべるのは「便の数が少ない方、同じなら価値が大きい方」です。これを、1つの数にまとめます。

```
費用 = 便の数 × 10^12 − 価値の合計
```

価値の合計は多くても `300 × 10^9 = 3 × 10^11` なので、便の数が1つ違えば、価値でひっくり返ることはありません。費用が最小のものが、求める行き方です。

便 i → j の費用は `10^12 − A_j`（着いた都市のお土産）とし、出発の都市の分は最後に足します。

numpy で、行列ごとまとめて計算します。

## 小さい例で確認

入力
```text
3
30 50 70
NYY
NNY
NNN
2
1 3
3 1
```

出力
```text
1 100
Impossible
```

1 → 3 の直行便で、30 + 70 です。

## コード

```python
import sys
import numpy as np
input = sys.stdin.readline

N = int(input())
A = np.array(input().split(), dtype=np.int64)
BIG = 10**12
INF = 10**18
dist = np.full((N, N), INF, dtype=np.int64)
for i in range(N):
    row = np.frombuffer(input().strip().encode(), dtype=np.uint8) == ord("Y")
    dist[i, row] = BIG - A[row]
for k in range(N):
    dist = np.minimum(dist, dist[:, k:k + 1] + dist[k:k + 1, :])
for _ in range(int(input())):
    u, v = map(int, input().split())
    d = int(dist[u - 1, v - 1])
    if d > INF // 2:
        print("Impossible")
    else:
        flights = -(-d // BIG)  # 切り上げ
        print(flights, flights * BIG - d + int(A[u - 1]))
```

計算量：O(N³ + Q)

## 間違えやすいところ

- INF 同士を足しても int64 をこえないようにします（10^18 × 2 は大丈夫）。

## 覚えておきたいこと

「1番目の条件、同じなら2番目の条件」は、**大きな重みを掛けて1つの数**にまとめられる。
