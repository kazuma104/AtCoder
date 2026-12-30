# ABC424 G - Set list

[問題ページ](https://atcoder.jp/contests/abc424/tasks/abc424_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：人数の多い曲から順に選ぶナップサック**

## 問題の要約

アイドル i は A_i 曲まで踊れます。曲 j には違うアイドル B_j 人が必要で、盛り上がりは C_j です。曲を選んで、盛り上がりの合計を最大にしてください。

- N, M ≤ 100

## 考え方

### 選んだ曲に、アイドルを割り当てられるか

選んだ曲を、人数の多い順に b_1 ≥ b_2 ≥ … と並べます。割り当てられる条件は、どの k についても、

```
b_1 + … + b_k ≤ Σ_i min(A_i, k)
```

であることが知られています（**ゲール・ライザーの定理**）。右辺は、「k 曲だけなら、アイドル全員で何回踊れるか」です（1人は1曲に1回しか踊れない）。

### DP

曲を B の大きい順に並べて、順に「選ぶか選ばないか」を決めます。選んだ曲は、いつも大きい順に並んでいるので、今まで選んだ曲数 k と人数の合計 s だけで、k 番目の条件を調べられます。

`dp[k][s]` = 盛り上がりの合計の最大。s は `Σ min(A_i, k)` 以下だけを考えます。

`100 × 100 × 10000` = 1億回なので、numpy で s についてまとめて計算します。

## 小さい例で確認

入力
```text
3 3
2 2 1
2 10
3 10
2 10
```

出力
```text
20
```

5回までしか踊れないので、人数 2 と 3、または 2 と 2 の2曲が選べます。

## コード

```python
import numpy as np

N, M = map(int, input().split())
A = list(map(int, input().split()))
songs = sorted((tuple(map(int, input().split())) for _ in range(M)), reverse=True)
limit = [sum(min(a, k) for a in A) for k in range(M + 1)]
top = limit[M]
LOW = -(1 << 60)
dp = np.full((M + 1, top + 1), LOW, dtype=np.int64)
dp[0, 0] = 0
for i, (b, c) in enumerate(songs):
    for k in range(i, -1, -1):  # k 曲 -> k + 1 曲
        n = limit[k + 1] + 1 - b  # 使える s の個数
        if n > 0:
            np.maximum(dp[k + 1, b:b + n], dp[k, :n] + c, out=dp[k + 1, b:b + n])
print(dp.max())
```

計算量：O(M² × ΣA)

## 間違えやすいところ

- 合計だけを見ると、1人が同じ曲で2回踊ることになってしまいます。

## 覚えておきたいこと

人数の割り当ての条件は、**大きい順の、最初の k 個の合計**だけを見ればよい（ゲール・ライザー）。
