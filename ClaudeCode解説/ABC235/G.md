# ABC235 G - Gardens

[問題ページ](https://atcoder.jp/contests/abc235/tasks/abc235_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：空の庭を選ぶ包除原理**

## 問題の要約

N 個の庭に、リンゴ A 株、バナナ B 株、サクランボ C 株までを植えます。どの庭にも1株以上、同じ種類は1つの庭に1株までです。植え方は何通りですか（998244353 で割った余り）。

- N ≤ 5×10^6

## 考え方

### 「空の庭があってもよい」なら簡単

庭が n 個で、空でもよいとすると、種類ごとに独立に「n 個から A 個以下を選ぶ」ので、

```
S(n, A) × S(n, B) × S(n, C)     S(n, k) = C(n,0) + C(n,1) + ... + C(n,k)
```

### 包除原理

「全部の庭が空でない」方法の数は、空にする庭を i 個選んで足し引きすれば求まります。

```
Σ (−1)^i × C(N, i) × S(N−i, A) × S(N−i, B) × S(N−i, C)
```

### S を速く計算する

パスカルの三角形の性質（`C(n+1, j) = C(n, j) + C(n, j−1)`）から、

```
S(n+1, k) = 2 × S(n, k) − C(n, k)
```

なので、n を 0 から順に増やしながら、1回ずつ O(1) で更新できます。

N が500万なので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 2 1 0
```

出力
```text
5
```

庭ごとに（リ,リ）（リ,バ）（バ,リ）（リバ,リ）（リ,リバ）の5通りです。

## コード

```python
def main():
    N, A, B, C = map(int, input().split())
    MOD = 998244353
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (N + 1)
    inv[N] = pow(fact[N], MOD - 2, MOD)
    for i in range(N, 0, -1):
        inv[i - 1] = inv[i] * i % MOD

    a = b = c = 1  # S(0, A), S(0, B), S(0, C)
    ia, ib, ic = inv[A], inv[B], inv[C]
    ans = 0
    for n in range(N + 1):
        ways = inv[n] * inv[N - n] % MOD * a % MOD * b % MOD * c % MOD
        if (N - n) % 2 == 0:
            ans += ways
        else:
            ans -= ways
        # S(n+1, k) = 2 S(n, k) - C(n, k)
        f = fact[n]
        a = (2 * a - (f * ia % MOD * inv[n - A] if n >= A else 0)) % MOD
        b = (2 * b - (f * ib % MOD * inv[n - B] if n >= B else 0)) % MOD
        c = (2 * c - (f * ic % MOD * inv[n - C] if n >= C else 0)) % MOD
    print(ans % MOD * fact[N] % MOD)


main()
```

計算量：O(N)

## 間違えやすいところ

- 苗を全部植える必要はないので、「ちょうど A 個」ではなく「A 個以下」です。

## 覚えておきたいこと

「どれも空でない」は**包除原理**。C の途中までの和は、**n を 1 増やす式**で更新できる。
