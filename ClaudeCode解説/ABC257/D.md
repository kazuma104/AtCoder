# ABC257 D - Jumping Takahashi 2

[問題ページ](https://atcoder.jp/contests/abc257/tasks/abc257_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番きつい1回を最小にする**

## 問題の要約

N 個のジャンプ台があり、i から j へは `P_i × S ≥ |x_i − x_j| + |y_i − y_j|` のとき飛べます。ある台から始めて、何回かのジャンプでどの台にも行けるようにする、最小の S を求めてください。

- N ≤ 200

## 考え方

i から j へ直接飛ぶのに必要な S は、`距離 ÷ P_i` の切り上げです。

何回かのジャンプで行くときに必要な S は、使うジャンプの**最大値**です。だから、「道の上の最大値」が最小になる道を求めます。

これは、**ワーシャル・フロイド法**の「足し算」を「max」に変えれば求まります。

```
D[i][j] = min(D[i][j], max(D[i][k], D[k][j]))
```

始める台 i ごとに、`D[i][j]` の最大が必要な S です。その最小が答えです。numpy で速く計算します。

## 小さい例で確認

入力
```text
3
0 0 1
3 0 2
0 4 5
```

出力
```text
2
```

台3から始めると、台1へ 1、台2へ 2 で行けます。

## コード

```python
import numpy as np

N = int(input())
data = np.array([list(map(int, input().split())) for _ in range(N)], dtype=np.int64)
x, y, p = data.T
distance = np.abs(x[:, None] - x) + np.abs(y[:, None] - y)
D = -(-distance // p[:, None])  # 切り上げの割り算
for k in range(N):
    D = np.minimum(D, np.maximum(D[:, k, None], D[k]))
print(D.max(axis=1).min())
```

計算量：O(N³)

## 間違えやすいところ

- 割り算は**切り上げ**です。
- パワーは飛ぶ前の台のものなので、i→j と j→i で必要な S が違います。

## 覚えておきたいこと

「一番きつい所を最小にする道」は、**max を使ったワーシャル・フロイド法**。
