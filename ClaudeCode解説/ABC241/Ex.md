# ABC241 Ex - Card Deck Score

[問題ページ](https://atcoder.jp/contests/abc241/tasks/abc241_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：部分分数分解で係数を求める**

## 問題の要約

数 A_i のカードが B_i 枚ずつあります。M 枚選ぶ全部の選び方（同じ数は区別しない）について、選んだ数の積を合計してください（998244353 で割った余り）。

- N ≤ 16、M ≤ 10^18、B_i ≤ 10^17

## 考え方

### 多項式で表す

A を0〜B 枚選ぶことを `1 + Ax + A²x² + … + A^B x^B` と書くと、これを全部掛けたものの `x^M` の係数が答えです。等比数列の和なので、

```
(1 − (A_i x)^(B_i + 1)) / (1 − A_i x)
```

### 分子を展開する

分子は N 個の `(1 − …)` の積なので、「どれを選ぶか」で `2^N` = 65536 個の項に分かれます。選んだ集合を T とすると、次数は `s = Σ (B_i + 1)`、係数は `±(A_i^(B_i+1) の積)` です。

### 分母

A_i が全部違うので、**部分分数分解**ができます。

```
1 / Π(1 − A_i x) = Σ c_i / (1 − A_i x)     c_i = Π_{j≠i} A_i / (A_i − A_j)
```

`1/(1 − A_i x)` の `x^m` の係数は `A_i^m` なので、分母全体の係数は `Σ c_i × A_i^m` です。

### 合わせる

集合 T ごとに `m = M − s`（0 以上のときだけ）として足します。`A_i^(M−s)` は、T に1つ加えるごとに `A_i^(−(B_j+1))` を掛けるだけで計算できます。

## 小さい例で確認

入力
```text
2 2
2 1
3 5
```

出力
```text
15
```

2×3 = 6 と 3×3 = 9 で 15 です（2 は1枚しかない）。

## コード

```python
def main():
    N, M = map(int, input().split())
    MOD = 998244353
    A = []
    B = []
    for _ in range(N):
        a, b = map(int, input().split())
        A.append(a)
        B.append(b + 1)

    # 分子の展開：集合ごとの次数と係数
    degree = [0]
    coef = [1]
    for a, b in zip(A, B):
        p = -pow(a, b, MOD)
        degree += [d + b for d in degree]
        coef += [c * p % MOD for c in coef]

    ans = 0
    for i in range(N):
        c = pow(A[i], M, MOD)
        for j in range(N):
            if j != i:
                c = c * A[i] % MOD * pow(A[i] - A[j], -1, MOD) % MOD
        value = [c]  # c × A_i^(M - 次数)
        for b in B:
            p = pow(A[i], -b, MOD)
            value += [v * p % MOD for v in value]
        for d, x, v in zip(degree, coef, value):
            if d <= M:
                ans += x * v
        ans %= MOD
    print(ans)


main()
```

計算量：O(2^N × N)

## 間違えやすいところ

- 次数が M を超える項は、足してはいけません。

## 覚えておきたいこと

分母が `(1 − A_i x)` の積なら、**部分分数分解**で、とても大きな次数の係数もすぐに分かる。
