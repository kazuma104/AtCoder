# ABC245 Ex - Product Modulo 2

[問題ページ](https://atcoder.jp/contests/abc245/tasks/abc245_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：素数のべきごとに分ける**

## 問題の要約

0〜M−1 の数を K 個並べた列で、積を M で割った余りが N になるものは何通りですか（998244353 で割った余り）。

- K ≤ 10^9、M ≤ 10^12

## 考え方

### 素数のべきに分ける

M を素因数分解して `p^e` の積にすると、**中国剰余定理**から、`p^e` ごとに別々に考えて、答えを掛け合わせればよいです。

### 1つの p^e について

積が p でちょうど v 回割れる場合（v < e）を考えます。

- K 個の数が p で割れる回数を `v_1, …, v_K`（合計 v）と分ける方法は `C(v + K − 1, v)` 通り
- p で割り切れない部分の自由さを数えて計算すると、**決まった1つの値**（v 回割れるもの）になる列の数は

```
g(v) = (p−1)^(K−1) × p^((e−1)(K−1)) × C(v+K−1, v)
```

になります。

- N が p でちょうど v 回（v < e）割れる → 答えは `g(v)`
- N が p^e の倍数 → 全部の `p^(eK)` 通りから、0 にならないものを引く。v 回割れる値は `p^(e−v−1) × (p−1)` 個あるので、それぞれ g(v) を掛けて引く

割り算が出てこない形にしてあるので、p や p−1 が 998244353 の倍数でも大丈夫です。

## 小さい例で確認

入力
```text
2 0 4
```

出力
```text
8
```

(0,*) と (*,0) の7通りと、(2,2) です。

## コード

```python
from math import comb


def main():
    K, N, M = map(int, input().split())
    MOD = 998244353

    def solve(p, e):
        base = pow(p - 1, K - 1, MOD) * pow(p, (e - 1) * (K - 1), MOD) % MOD

        def g(v):  # ちょうど v 回割れる、決まった 1 つの値になる列の数
            return base * (comb(v + K - 1, v) % MOD) % MOD

        n = N % p**e
        if n != 0:
            v = 0
            while n % p == 0:
                n //= p
                v += 1
            return g(v)
        total = pow(p, e * K, MOD)
        for v in range(e):
            total -= g(v) * (p**(e - v - 1) * (p - 1) % MOD)
        return total % MOD

    ans = 1
    m = M
    p = 2
    while p * p <= m:
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            ans = ans * solve(p, e) % MOD
        p += 1
    if m > 1:
        ans = ans * solve(m, 1) % MOD
    print(ans)


main()
```

計算量：O(√M)

## 間違えやすいところ

- p が 998244353 そのものになることもあるので、「p で割る」計算をしないようにします。

## 覚えておきたいこと

「M で割った余り」の数え上げは、**素数のべきごと**に分けて掛け合わせる。
