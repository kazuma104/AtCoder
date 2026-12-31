# ABC243 F - Lottery

[問題ページ](https://atcoder.jp/contests/abc243/tasks/abc243_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：何回出たかを順に決めるDP**

## 問題の要約

くじを引くと、賞品 i が確率 `W_i ÷ (W の合計)` で出ます。K 回引いて、ちょうど M 種類が手に入る確率を求めてください（mod 998244353）。

- K, N ≤ 50

## 考え方

賞品 i の確率を p_i とします。それぞれ x_1, x_2, …, x_N 回出る確率は、

```
K! ÷ (x_1! x_2! … x_N!) × p_1^x_1 × p_2^x_2 × …
```

です（どの順番で出るかが `K! ÷ (…)` 通り）。

これは賞品ごとの掛け算の形なので、賞品を1つずつ見る DP ができます。

`dp[m][k]` = 今までの賞品で、m 種類が出て、合計 k 回になるときの、`p^x ÷ x!` の積の合計

賞品 i が x 回出るとすると、

- x = 0：m も k も変わらない
- x ≥ 1：m が 1 増え、k が x 増える。`p_i^x ÷ x!` を掛ける

答えは `K! × dp[M][K]` です。

## 小さい例で確認

入力
```text
2 1 2
1
1
```

出力
```text
499122177
```

2回とも同じ賞品なので 1/2 です。

## コード

```python
def main():
    N, M, K = map(int, input().split())
    W = [int(input()) for _ in range(N)]
    MOD = 998244353
    fact = [1] * (K + 1)
    for i in range(1, K + 1):
        fact[i] = fact[i - 1] * i % MOD
    total = pow(sum(W), MOD - 2, MOD)

    dp = [[0] * (K + 1) for _ in range(M + 1)]
    dp[0][0] = 1
    for w in W:
        p = w * total % MOD
        weight = [pow(p, x, MOD) * pow(fact[x], MOD - 2, MOD) % MOD for x in range(K + 1)]
        for m in range(M, 0, -1):  # 大きい方から（同じ賞品を 2 回使わない）
            for k in range(K, 0, -1):
                for x in range(1, k + 1):
                    dp[m][k] += dp[m - 1][k - x] * weight[x]
                dp[m][k] %= MOD
    print(dp[M][K] * fact[K] % MOD)


main()
```

計算量：O(N × M × K²)

## 間違えやすいところ

- 確率の式の `K! ÷ (…)`（出る順番の数）を忘れないようにします。

## 覚えておきたいこと

「それぞれ何回出るか」の数え上げは、**x! で割った値**を掛けていき、最後に K! を掛ける。
