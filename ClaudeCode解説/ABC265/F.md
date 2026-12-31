# ABC265 F - Manhattan Cafe

[問題ページ](https://atcoder.jp/contests/abc265/tasks/abc265_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：斜めの累積和で速くする**

## 問題の要約

N 次元の整数の点 p, q があります。p からも q からもマンハッタン距離が D 以下の整数の点は何個ありますか（998244353 で割った余り）。

- N ≤ 100、D ≤ 1000

## 考え方

次元を1つずつ処理します。`dp[a][b]` = 今までの次元で、p からの距離の合計が a、q からの距離の合計が b になる選び方の数、とします。

1つの次元で、p と q の差を c とします。その次元の座標の選び方は3種類です。

1. p と q の間（両端も含む）：距離は (t, c−t)、t = 0〜c
2. p より外側に k（k ≥ 1）：距離は (k, c+k)
3. q より外側に k（k ≥ 1）：距離は (c+k, k)

そのまま計算すると、1つの状態に D 回くらいかかり、全部で 1000億回になってしまいます。

足す場所を見ると、1 は**右上がりの斜め**、2 と 3 は**右下がりの斜め**の続いた範囲です。だから、斜め方向の**累積和**を2種類作っておけば、どれも引き算だけで求まります。

## 小さい例で確認

入力
```text
1 2
0
1
```

出力
```text
4
```

−1, 0, 1, 2 です。

## コード

```python
import numpy as np

N, D = map(int, input().split())
P = list(map(int, input().split()))
Q = list(map(int, input().split()))
MOD = 998244353
S = D + 1
dp = np.zeros((S, S), dtype=np.int64)
dp[0, 0] = 1
for p, q in zip(P, Q):
    c = abs(p - q)
    if c > 2 * D:
        dp[:] = 0
        break
    # down[a][b] = dp[a][b] + dp[a-1][b-1] + dp[a-2][b-2] + …
    down = dp.copy()
    for a in range(1, S):
        down[a, 1:] += down[a - 1, :-1]
    # up[a][b+c] = dp[a][b] + dp[a-1][b+1] + …（b がマイナスの所も c 個用意する）
    up = np.zeros((S, S + c + 1), dtype=np.int64)
    up[:, c:c + S] = dp
    for a in range(1, S):
        up[a, :-1] += up[a - 1, 1:]

    new = up[:, :S].copy()  # 間にある場合
    if c + 1 < S:
        new[c + 1:] -= up[:S - c - 1, c + 1:c + 1 + S]
    if c + 1 < S:
        new[1:, c + 1:] += down[:-1, :S - c - 1]  # p の外側
        new[c + 1:, 1:] += down[:S - c - 1, :-1]  # q の外側
    dp = new % MOD
print(int(dp.sum() % MOD))
```

計算量：O(N D²)

## 間違えやすいところ

- c = 0 のときも、「間」は1通り（t = 0）、外側は両側にあります。上の式でそのまま正しく数えられます。

## 覚えておきたいこと

DP で足す範囲が斜めに続いているなら、**斜めの累積和**を作る。
