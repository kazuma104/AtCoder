# ABC234 F - Reordering

[問題ページ](https://atcoder.jp/contests/abc234/tasks/abc234_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字ごとに、入れる場所を選ぶ**

## 問題の要約

文字列 S から1文字以上選び、好きな順に並べます。できる文字列は何種類ですか（998244353 で割った余り）。

- |S| ≤ 5000

## 考え方

文字の種類ごとに、「何個使うか」と「どの場所に置くか」を決めれば、文字列が1つに決まります。

文字を a, b, c, … の順に加えていきます。`dp[n]` = 今までの文字で、長さ n の文字列を作る方法の数、とします。新しい文字を k 個加えると、長さ n + k の中から置く場所を選ぶので `C(n + k, k)` 通りです。

```
新しい dp[n + k] += dp[n] × C(n + k, k)
```

### 計算量

文字 c の個数を m とすると、1文字の計算は O(|S| × m) です。m の合計は |S| なので、全部で O(|S|²) です。

`C(n+k, k) = (n+k)! ÷ (n! k!)` なので、`dp[n] ÷ n!` を持っておくと、`÷ k!` を掛けるだけで済みます。numpy でまとめて計算します。

## 小さい例で確認

入力
```text
aab
```

出力
```text
8
```

a, b, aa, ab, ba, aab, aba, baa の8種類です。

## コード

```python
import numpy as np
from collections import Counter

S = input()
N = len(S)
MOD = 998244353
fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [pow(f, MOD - 2, MOD) for f in fact]

dp = np.zeros(N + 1, dtype=np.int64)  # dp[n] = (方法の数) ÷ n!
dp[0] = 1
for m in Counter(S).values():
    new = dp.copy()
    for k in range(1, m + 1):
        new[k:] = (new[k:] + dp[:-k] * inv[k]) % MOD
    dp = new
print(sum(x * fact[n] for n, x in enumerate(dp.tolist()) if n > 0) % MOD)
```

計算量：O(|S|²)

## 間違えやすいところ

- 空の文字列は数えません。

## 覚えておきたいこと

並べ替えの種類は、**文字ごとに置く場所を選ぶ**（C を掛ける）DP。
