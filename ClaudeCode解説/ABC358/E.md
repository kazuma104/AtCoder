# ABC358 E - Alphabet Tiles

[問題ページ](https://atcoder.jp/contests/abc358/tasks/abc358_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字の種類ごとに、置く場所を選ぶ**

## 問題の要約

大文字の文字列のうち、長さが 1 以上 K 以下で、それぞれの文字 i が C_i 個以下のものは何通りですか（998244353 で割った余り）。

- K ≤ 1000

## 考え方

文字を1種類ずつ加えていきます。`dp[n]` = 今までの種類の文字だけでできた、長さ n の文字列の数とします。

次の文字を c 個加えて長さ n にするには、n 個の場所から、その文字を置く c か所を選びます。残りの場所には、今までの文字列がそのままの順番で入ります。

```
new[n] = Σ_{c = 0}^{C_i} dp[n − c] × C(n, c)
```

26 種類 × 1000 × 1000 = 2600万回なので、numpy でまとめて計算します。

答えは dp[1] 〜 dp[K] の合計です。

## 小さい例で確認

入力
```text
2
2 1 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
```

出力
```text
10
```

長さ1が3通り、長さ2は AA と、違う2文字の6通りで7通りです。

## コード

```python
import numpy as np

K = int(input())
C = list(map(int, input().split()))
MOD = 998244353
# comb[c][n] = C(n, c)
comb = np.zeros((K + 1, K + 1), dtype=np.int64)
comb[0, :] = 1
for n in range(1, K + 1):
    comb[1:, n] = (comb[1:, n - 1] + comb[:-1, n - 1]) % MOD
dp = np.zeros(K + 1, dtype=np.int64)
dp[0] = 1
for limit in C:
    new = np.zeros(K + 1, dtype=np.int64)
    for c in range(min(limit, K) + 1):
        new[c:] += dp[:K + 1 - c] * comb[c, c:] % MOD
    dp = new % MOD
print(int(dp[1:].sum()) % MOD)
```

計算量：O(26 K²)

## 間違えやすいところ

- 長さ 0 の文字列は数えません。

## 覚えておきたいこと

文字列の数え上げは、**文字の種類ごとに、置く場所を選ぶ**（二項係数の DP）。
