# ABC358 G - AtCoder Tour

[問題ページ](https://atcoder.jp/contests/abc358/tasks/abc358_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：よいマスに着いたら、ずっと動かない**

## 問題の要約

H×W のマスで、K 回、「その場にとどまるか、隣のマスに動き、着いたマスの A の値をもらう」を行います。合計の最大値を求めてください。

- H, W ≤ 50、K ≤ 10^9

## 考え方

K は大きいですが、最後にとどまるマスを決めたら、そこまでは同じマスを2度通る必要がありません（通った中で一番よいマスにとどまった方が得なため）。だから、動くのは多くても `H × W` 回です。

`dp[t][i][j]` = t 回の行動の後、マス (i, j) にいるときの合計の最大とします。t が `min(K, HW)` になるまで計算し、残りの `K − t` 回は、そこにとどまるとします。

```
答え = max_{i, j} ( dp[t][i][j] + (K − t) × A[i][j] )
```

1回の計算は、上下左右にずらした表との最大を取るだけなので、numpy で行います。

## 小さい例で確認

入力
```text
2 3 3
1 2
2 1 2
3 4 5
```

出力
```text
14
```

(2,2) の 4、(2,3) の 5、5 で 14 です。

## コード

```python
import numpy as np

H, W, K = map(int, input().split())
si, sj = map(int, input().split())
A = np.array([list(map(int, input().split())) for _ in range(H)], dtype=np.int64)
NONE = -(1 << 60)
steps = min(K, H * W)
dp = np.full((H + 2, W + 2), NONE, dtype=np.int64)  # まわりを 1 マス広げておく
dp[si, sj] = 0
for _ in range(steps):
    best = dp[1:-1, 1:-1].copy()
    for near in (dp[:-2, 1:-1], dp[2:, 1:-1], dp[1:-1, :-2], dp[1:-1, 2:]):
        np.maximum(best, near, out=best)
    dp[1:-1, 1:-1] = best + A
result = dp[1:-1, 1:-1]
result = np.where(result >= 0, result + (K - steps) * A, 0)
print(result.max())
```

計算量：O((HW)²)

## 間違えやすいところ

- K が HW より小さいときは、K 回だけ計算します。

## 覚えておきたいこと

とても長く続ける問題は、**動くのは初めの少しだけ**で、後は同じことをくり返す。
