# ABC309 G - Ban Permutation

[問題ページ](https://atcoder.jp/contests/abc309/tasks/abc309_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：だめな場所に置いたものを、足し引きして数える**

## 問題の要約

1〜N を並べ替えた P のうち、全部の i で `|P_i − i| ≥ X` となるものは何通りですか（998244353 で割った余り）。

- N ≤ 100、X ≤ 5

## 考え方

条件を満たさない i（`|P_i − i| < X`）は、P_i の候補が `i − X + 1 〜 i + X − 1` の、多くても9個です。こちらの方が数えやすいので、**包除原理**を使います。

`count[j]` = 「だめな i を j 個選んで、その P_i をだめな範囲の中で決める方法の数」とすると、残りの `N − j` 個は自由に並べられるので、

```
答え = Σ_j (−1)^j × count[j] × (N − j)!
```

です。

### count を求める

i を 1 から順に見て、「どの数を使ったか」を覚えます。i の近くの9個（`i − X + 1 〜 i + X − 1`）だけを**ビット**で覚えればよいです。i が1つ進むと、範囲も1つずれます。

状態は「選んだ個数 j（100）× ビット（512）」で、これを100回、9通りずつ更新します。numpy で計算します。

## 小さい例で確認

入力
```text
3 2
```

出力
```text
0
```

2番目は 1, 2, 3 のどれでも差が1以下なので、作れません。

## コード

```python
import numpy as np

N, X = map(int, input().split())
MOD = 998244353
width = 2 * X - 1
masks = np.arange(1 << width)
# dp[j][ビット] ビット b は、数 i - X + 1 + b を使ったこと
dp = np.zeros((N + 2, 1 << width), dtype=np.int64)
dp[0, 0] = 1
for i in range(1, N + 1):
    new = dp.copy()
    for b in range(width):
        if 1 <= i - X + 1 + b <= N:
            free = masks[masks >> b & 1 == 0]
            new[1:, free | 1 << b] += dp[:-1, free]
    # 範囲を 1 つずらす
    new %= MOD
    dp = np.zeros_like(dp)
    dp[:, :1 << (width - 1)] = (new[:, 0::2] + new[:, 1::2]) % MOD
count = dp.sum(axis=1).tolist()
fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
print(sum((-1) ** j * count[j] * fact[N - j] for j in range(N + 1)) % MOD)
```

計算量：O(N² × 2^(2X−1) × X)

## 間違えやすいところ

- 1 より小さい数や N より大きい数は選べません。

## 覚えておきたいこと

「近くに置いてはいけない」並べ方は、**近くに置いたものを数えて包除原理**。近くの使い方はビットで覚える。
