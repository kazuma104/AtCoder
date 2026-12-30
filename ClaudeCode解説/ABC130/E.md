# ABC130 E - Common Subsequence

[問題ページ](https://atcoder.jp/contests/abc130/tasks/abc130_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二次元DP**

## 問題の要約

数列 S と T から部分列を1つずつ取り出し、列として同じになる組は何通りありますか（取り出す位置が違えば別と数え、空の列も含みます）。10^9+7 で割った余りを求めてください。

- 長さ ≤ 2000

## 考え方

`dp[i][j]` を「S の最初の i 個と、T の最初の j 個から取り出す、同じ列の組の数」とします。

S の i 番目を使うかどうかで分けると、

- 使わない → `dp[i−1][j]`
- 使う → T の中の同じ値の位置 j' を選んで対応させる。その前は `dp[i−1][j'−1]` 通り

```
dp[i][j] = dp[i−1][j] + Σ（j' ≤ j で T[j'] = S[i] のもの） dp[i−1][j'−1]
```

右側の合計は、j を増やしながら足していけばよいので、累積和になります。

2000×2000 = 400万回の計算を、numpy で1行ずつまとめて行います。

## 小さい例で確認

入力
```text
2 2
1 3
3 1
```

出力
```text
3
```

空同士、1 同士、3 同士の3通りです。

## コード

```python
import numpy as np

N, M = map(int, input().split())
S = list(map(int, input().split()))
T = np.array(input().split(), dtype=np.int64)
MOD = 10**9 + 7

dp = np.ones(M + 1, dtype=np.int64)  # 空同士の 1 通り
for s in S:
    # T[j'] = s の場所だけ、1つ前の値を足していく
    added = np.cumsum(np.where(T == s, dp[:-1], 0))
    dp[1:] += added
    dp %= MOD
print(int(dp[-1]))
```

計算量：O(NM)

## 間違えやすいところ

- 空の列同士も1通りと数えます。
- `dp[:-1]` を使った計算は、`dp` を書き換える前に全部済ませる必要があります。

## 覚えておきたいこと

2つの列を比べる DP は、**(S の何番目まで, T の何番目まで)** を状態にする。
