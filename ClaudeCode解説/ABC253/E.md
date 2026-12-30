# ABC253 E - Distance Sequence

[問題ページ](https://atcoder.jp/contests/abc253/tasks/abc253_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：累積和で両側の合計を求める**

## 問題の要約

長さ N、値 1〜M の数列で、隣り合う差が全部 K 以上のものは何通りですか（998244353 で割った余り）。

- N ≤ 1000、M ≤ 5000

## 考え方

`dp[a]` = 最後の値が a の数列の数、とします。

次の値を x にできるのは、1つ前が `x − K` 以下か、`x + K` 以上のときです。だから、

```
新しい dp[x] = (dp[1] + … + dp[x−K]) + (dp[x+K] + … + dp[M])
```

これは**累積和**ですぐに求まります。計算は `N × M` = 500万回です。numpy でまとめて計算します。

K = 0 のときは、x 自身を両方で数えてしまうので、「全部の合計」にします。

## 小さい例で確認

入力
```text
2 3 1
```

出力
```text
6
```

違う数の組なので 3×2 = 6 通りです。

## コード

```python
import numpy as np

N, M, K = map(int, input().split())
MOD = 998244353
dp = np.ones(M, dtype=np.int64)
for _ in range(N - 1):
    if K == 0:
        dp = np.full(M, dp.sum() % MOD)
        continue
    total = np.concatenate([[0], np.cumsum(dp)])  # total[i] = 最初の i 個の合計
    new = np.zeros(M, dtype=np.int64)
    new[K:] += total[1:M - K + 1]  # 小さい側
    new[:M - K] += total[M] - total[K:M]  # 大きい側
    dp = new % MOD
print(int(dp.sum() % MOD))
```

計算量：O(NM)

## 間違えやすいところ

- K = 0 のとき、そのままだと x が2回数えられます。

## 覚えておきたいこと

「範囲の合計で次が決まる DP」は、**累積和**で速くする。
