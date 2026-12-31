# ABC159 F - Knapsack for All Segments

[問題ページ](https://atcoder.jp/contests/abc159/tasks/abc159_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左端の選び方をかけるDP**

## 問題の要約

数列の全部の区間 [L, R] について、「区間の中から、合計が S になるように選ぶ方法の数」を合計し、998244353 で割った余りを求めてください。

- N, S ≤ 3000

## 考え方

合計が S になる選び方が、**何個の区間に含まれるか**を数えます。選んだ中の一番左が x、一番右が y なら、L は x 通り、R は `N − y + 1` 通りです。

### DP

`dp[s]` を「合計が s になる（選び方, L）の組の数」とします。i 番目の数を見るとき、

1. `dp[0]` を 1 増やす（L = i から始める場合が加わる。i 番目を最初に選ぶとき、L は 1〜i の i 通り）
2. ナップサックと同じように、i 番目を選ぶ場合を加える：`dp[s] += dp[s − A_i]`
3. `dp[S]` を答えに足す（R = i のとき）

numpy で、2 の更新をまとめて行います。

## 小さい例で確認

入力
```text
3 4
2 2 4
```

出力
```text
5
```

{2,2} は2個の区間に、{4} は3個の区間に含まれて、合計5です。

## コード

```python
import numpy as np

N, S = map(int, input().split())
A = list(map(int, input().split()))
MOD = 998244353

dp = np.zeros(S + 1, dtype=np.int64)
ans = 0
for a in A:
    dp[0] += 1  # L をここにする場合
    new = dp.copy()
    if a <= S:
        new[a:] += dp[:-a]
    dp = new % MOD
    ans += int(dp[S])  # R をここにする場合
print(ans % MOD)
```

計算量：O(NS)

## 間違えやすいところ

- 区間ごとに DP をすると、O(N²S) になってしまいます。

## 覚えておきたいこと

「全部の区間の合計」は、**1つの選び方が何個の区間に入るか**を数える。
