# ABC458 E - Count 123

[問題ページ](https://atcoder.jp/contests/abc458/tasks/abc458_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2 を仕切りにして、間に 1 か 3 を入れる**

## 問題の要約

1 を X_1 個、2 を X_2 個、3 を X_3 個並べた数列で、隣同士の差がどこも 1 以下のものの個数を、998244353 で割った余りで求めてください。

- X_i ≤ 10^6

## 考え方

だめなのは、1 と 3 が隣り合うことだけです。

2 を X_2 個並べると、間と両はしに、`X_2 + 1` 個の**すき間**ができます。1つのすき間に入れられるのは、1 だけか、3 だけです（または空）。

1 が入るすき間の個数を k とします。

- すき間の選び方：`C(X_2 + 1, k)`
- 1 を k 個のすき間に、どれも1個以上入れる方法：`C(X_1 − 1, k − 1)`
- 3 を残りの `m = X_2 + 1 − k` 個のすき間に、0 個でもよいので入れる方法：`C(X_3 + m − 1, m − 1)`

これを掛けて、全部の k について足します。階乗の表を作っておけば、どれもすぐに計算できます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1 1 1
```

出力
```text
2
```

1, 2, 3 と 3, 2, 1 です。

## コード

```python
def main():
    MOD = 998244353
    a, b, c = map(int, input().split())
    size = a + b + c + 1
    fact = [1] * (size + 1)
    for i in range(1, size + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (size + 1)
    inv[size] = pow(fact[size], -1, MOD)
    for i in range(size, 0, -1):
        inv[i - 1] = inv[i] * i % MOD

    def C(n, k):
        if k < 0 or k > n:
            return 0
        return fact[n] * inv[k] % MOD * inv[n - k] % MOD

    ans = 0
    for k in range(1, min(a, b) + 1):
        ans += C(b + 1, k) * C(a - 1, k - 1) % MOD * C(c + b - k, b - k) % MOD
    print(ans % MOD)


main()
```

計算量：O(X_1 + X_2 + X_3)

## 間違えやすいところ

- 3 は 1 個以上あるので、3 のためのすき間が1つは必要です（k ≤ X_2）。

## 覚えておきたいこと

「この2つは隣り合わない」は、**どちらとも隣り合えるものを仕切りに**して、すき間で考える。
