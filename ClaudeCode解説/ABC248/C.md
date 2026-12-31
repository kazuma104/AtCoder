# ABC248 C - Dice Sum

[問題ページ](https://atcoder.jp/contests/abc248/tasks/abc248_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：合計ごとに数えるDP**

## 問題の要約

長さ N、値 1〜M の数列で、合計が K 以下のものは何通りですか（998244353 で割った余り）。

- N, M ≤ 50

## 考え方

`dp[s]` = 今まで決めた分の合計が s になる数列の数、とします。

次の値を 1〜M の中から決めると、

```
新しい dp[s + a] += dp[s]
```

N 回繰り返して、合計が K 以下のものを全部足します。計算は `N × K × M` = 約600万回です。

## 小さい例で確認

入力
```text
2 3 4
```

出力
```text
6
```

(1,1), (1,2), (1,3), (2,1), (2,2), (3,1) です。

## コード

```python
N, M, K = map(int, input().split())
MOD = 998244353
dp = [0] * (K + 1)
dp[0] = 1
for _ in range(N):
    new = [0] * (K + 1)
    for s in range(K + 1):
        if dp[s]:
            for a in range(1, min(M, K - s) + 1):
                new[s + a] += dp[s]
    dp = [x % MOD for x in new]
print(sum(dp) % MOD)
```

計算量：O(NMK)

## 間違えやすいところ

- 合計が K を超えるものは、もう持つ必要がありません。

## 覚えておきたいこと

「合計が○以下の数列の数」は、**合計を状態にした DP**。
