# ABC298 G - Strawberry War

[問題ページ](https://atcoder.jp/contests/abc298/tasks/abc298_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最小値を決めて、最大値を小さくする**

## 問題の要約

H×W のケーキを、T 回まっすぐに切って T + 1 切れに分けます（1回に、1つのケーキを2つにする）。それぞれのイチゴの数の、最大と最小の差をできるだけ小さくしてください。

- H, W ≤ 6

## 考え方

最大と最小の両方を同時に考えるのは大変です。そこで、**最小値を m と決めて**、「どのケーキも m 以上」という条件で、最大値をできるだけ小さくします。

m の候補は、長方形の合計のどれかなので、`21 × 21` = 441通りです。

### 区間の DP

`dp[長方形][t]` = その長方形を t 回切るときの、最大値の最小値（m より小さいものができるなら ∞）

- t = 0：合計が m 以上ならその合計、そうでなければ ∞
- t ≥ 1：最初の切り方を全部試し、左に t1 回、右に `t − 1 − t1` 回を割り当てる。最大値は2つの大きい方

### 441通りを同時に計算する

m ごとに計算すると遅いので、numpy で、dp の値を「m の候補の数だけ並んだ配列」にして、全部の m を同時に計算します。

答えは `dp[全体][T] − m` の最小値です。

## 小さい例で確認

入力
```text
2 2 1
1 2
3 4
```

出力
```text
2
```

縦に切ると 4 と 6 です。

## コード

```python
import numpy as np

H, W, T = map(int, input().split())
s = [list(map(int, input().split())) for _ in range(H)]
S = [[0] * (W + 1) for _ in range(H + 1)]
for i in range(H):
    for j in range(W):
        S[i + 1][j + 1] = S[i][j + 1] + S[i + 1][j] - S[i][j] + s[i][j]

rectangles = []  # 小さい長方形から順に
for h in range(1, H + 1):
    for w in range(1, W + 1):
        for a in range(H - h + 1):
            for c in range(W - w + 1):
                rectangles.append((a, a + h, c, c + w))
total = {(a, b, c, d): S[b][d] - S[a][d] - S[b][c] + S[a][c] for a, b, c, d in rectangles}
m = np.array(sorted(set(total.values())), dtype=np.int64)  # 最小値の候補
INF = 4 * 10**18

dp = {}
for a, b, c, d in rectangles:
    x = total[a, b, c, d]
    size = min((b - a) * (d - c), T + 1)  # 切る回数は size - 1 まで
    best = np.full((size, len(m)), INF, dtype=np.int64)
    best[0] = np.where(x >= m, x, INF)
    pairs = [((a, k, c, d), (k, b, c, d)) for k in range(a + 1, b)]
    pairs += [((a, b, c, k), (a, b, k, d)) for k in range(c + 1, d)]
    for p, q in pairs:
        P, Q = dp[p], dp[q]
        for t1 in range(len(P)):
            n = min(len(Q), size - 1 - t1)
            if n > 0:
                part = best[t1 + 1:t1 + 1 + n]
                np.minimum(part, np.maximum(P[t1], Q[:n]), out=part)
    dp[a, b, c, d] = best
print(int((dp[0, H, 0, W][T] - m).min()))
```

計算量：O((HW)² × (H + W) × (HW)²)（とても小さい定数）

## 間違えやすいところ

- 切るのは、1つのケーキだけです。ほかのケーキまで一緒に切れるわけではありません。

## 覚えておきたいこと

「最大 − 最小」を小さくするときは、**片方を全部試して、もう片方を最適化する**。
