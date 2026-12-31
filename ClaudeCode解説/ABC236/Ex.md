# ABC236 Ex - Distinct Multiples

[問題ページ](https://atcoder.jp/contests/abc236/tasks/abc236_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ値のグループに分ける包除原理**

## 問題の要約

A_i は 1 以上 M 以下の D_i の倍数で、全部違う数にします。数列 A は何通りですか（998244353 で割った余り）。

- N ≤ 16、M ≤ 10^18

## 考え方

### 「全部違う」を足し引きで

「違う」という条件をなくすと、数えるのは簡単です。そこで、番号を**グループに分け**、「同じグループの中は全部同じ値」とした場合を足し引きします。

大きさ s のグループには、係数 `(−1)^(s−1) × (s−1)!` を掛ければよいことが知られています。

グループの中の値は、全員の D の倍数、つまり**最小公倍数**の倍数なので、`M ÷ lcm` 個です。

### 集合の DP

`f[S]` = 集合 S を1つのグループにしたときの値 = `(−1)^(s−1) × (s−1)! × (M ÷ lcm(S))`

`dp[S]` = 集合 S をグループに分ける全部の方法についての、f の積の合計

S の中で一番番号の小さいものを含むグループ T を決めると、

```
dp[S] = Σ f[T] × dp[S から T を除いた集合]
```

約 `3^15` = 1400万回の計算なので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 6
2 3
```

出力
```text
5
```

3×2 = 6 通りのうち、(6,6) の1通りを除きます。

## コード

```python
from math import gcd


def main():
    N, M = map(int, input().split())
    D = list(map(int, input().split()))
    MOD = 998244353
    FULL = 1 << N
    sign = [1]  # (-1)^(s-1) × (s-1)!
    for s in range(1, N + 1):
        sign.append(-sign[-1] * s % MOD)
    lcm = [1] * FULL
    f = [0] * FULL
    for s in range(1, FULL):
        low = s & -s
        a, b = lcm[s ^ low], D[low.bit_length() - 1]
        lcm[s] = min(a // gcd(a, b) * b, M + 1)  # M を超えたら 0 個
        f[s] = M // lcm[s] % MOD * sign[bin(s).count("1") - 1] % MOD

    dp = [0] * FULL
    dp[0] = 1
    for s in range(1, FULL):
        low = s & -s
        rest = s ^ low
        total = 0
        t = rest
        while True:  # low を含むグループ low + t
            total += f[low | t] * dp[rest ^ t] % MOD
            if t == 0:
                break
            t = (t - 1) & rest
        dp[s] = total % MOD
    print(dp[-1])


main()
```

計算量：O(3^N)

## 間違えやすいところ

- 最小公倍数は大きくなりすぎるので、M を超えたら M+1 で止めておきます。

## 覚えておきたいこと

「全部違う」数え上げは、**グループ分けして係数 (−1)^(s−1)(s−1)!** を掛ける。
