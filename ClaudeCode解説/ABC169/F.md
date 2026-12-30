# ABC169 F - Knapsack for All Subsets

[問題ページ](https://atcoder.jp/contests/abc169/tasks/abc169_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3通りの選び方のDP**

## 問題の要約

N 個の数の全部の部分集合 T について、「T の部分集合で、合計が S になるもの」の個数を合計し、998244353 で割った余りを求めてください。

- N, S ≤ 3000

## 考え方

1つの数には、3つの場合があります。

1. T に入らない
2. T に入るが、合計には使わない
3. T に入り、合計にも使う

`dp[s]` を「合計が s になる場合の数」とすると、1 と 2 では合計が変わらないので2倍、3 では A_i だけ増えます。

```
new[s] = 2 × dp[s] + dp[s − A_i]
```

## 小さい例で確認

入力
```text
3 4
2 2 4
```

出力
```text
6
```

{2,2} を含む T は2通り、{4} を含む T は4通りで、合計6です。

## コード

```python
import numpy as np

N, S = map(int, input().split())
A = list(map(int, input().split()))
MOD = 998244353

dp = np.zeros(S + 1, dtype=np.int64)
dp[0] = 1
for a in A:
    new = 2 * dp
    if a <= S:
        new[a:] += dp[:-a]
    dp = new % MOD
print(int(dp[S]))
```

計算量：O(NS)

## 間違えやすいところ

- 部分集合 T ごとにナップサックをすると、2^3000 通りになります。

## 覚えておきたいこと

「部分集合の部分集合」は、1つの要素に **3通りの場合**がある。
