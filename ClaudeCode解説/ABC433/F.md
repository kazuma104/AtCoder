# ABC433 F - 1122 Subsequence 2

[問題ページ](https://atcoder.jp/contests/abc433/tasks/abc433_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前半の最後の文字を決めると、二項係数1つになる**

## 問題の要約

数字の文字列 S の部分列（続いていなくてもよい）で、「前半が全部 d、後半が全部 d + 1、長さが同じ」ものの個数を、998244353 で割った余りで求めてください。

- |S| ≤ 10^6

## 考え方

**前半の最後の文字**を決めます。それが場所 p の数字 d だとすると、

- 前半の残り：p より左の d（a 個）から k − 1 個選ぶ
- 後半：p より右の d + 1（b 個）から k 個選ぶ

個数は `Σ_k C(a, k − 1) × C(b, k)` です。`C(b, k) = C(b, b − k)` なので、「a 個と b 個を合わせた中から、合計 `b − 1` 個選ぶ」ことと同じです（**ヴァンデルモンドの公式**）。

```
Σ_k C(a, k − 1) C(b, b − k) = C(a + b, b − 1)
```

S を左から見ながら、「左にある個数」と「右にある個数」を数字ごとに持てば、場所ごとに O(1) です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1122
```

出力
```text
5
```

12 が 4 個、1122 が 1 個です。

## コード

```python
def main():
    S = list(map(int, input().strip()))
    MOD = 998244353
    n = len(S)
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (n + 1)
    inv[n] = pow(fact[n], -1, MOD)
    for i in range(n, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    left = [0] * 11
    right = [0] * 11
    for d in S:
        right[d] += 1
    ans = 0
    for d in S:
        a, b = left[d], right[d + 1]
        if b > 0:
            ans += fact[a + b] * inv[b - 1] % MOD * inv[a + 1] % MOD
        left[d] += 1
        right[d] -= 1
    print(ans % MOD)


main()
```

計算量：O(|S|)

## 間違えやすいところ

- 後半の文字が1つもない（b = 0）ときは 0 通りです。

## 覚えておきたいこと

部分列の数え上げは、**境目の文字を1つ決める**。二項係数の積の和は、ヴァンデルモンドで1つにまとまる。
