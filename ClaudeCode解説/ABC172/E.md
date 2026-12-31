# ABC172 E - NEQ

[問題ページ](https://atcoder.jp/contests/abc172/tasks/abc172_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：包除原理**

## 問題の要約

1〜M の数からなる長さ N の列 A, B を作ります。A の中は全部違い、B の中も全部違い、同じ場所では A_i ≠ B_i です。組の数を 10^9+7 で割った余りで求めてください。

- N ≤ M ≤ 5×10^5

## 考え方

A の作り方は `P(M, N) = M × (M−1) × ...`（N 個）通りです。A がどんな列でも、B の作り方の数は同じです。

### B の数え方

「A_i = B_i となる場所が1つもない」ものを数えます。包除原理を使います。

「少なくとも、選んだ k か所では A_i = B_i」となる B は、残りの `N−k` か所に、残りの `M−k` 個の数を並べるので `P(M−k, N−k)` 通りです。場所の選び方は `C(N, k)` 通りなので、

```
B の数 = Σ (−1)^k × C(N, k) × P(M−k, N−k)
```

答えは、これに `P(M, N)` を掛けたものです。

## 小さい例で確認

入力
```text
2 2
```

出力
```text
2
```

(1,2) と (2,1)、またはその逆です。

## コード

```python
N, M = map(int, input().split())
MOD = 10**9 + 7

fact = [1] * (M + 1)
for i in range(1, M + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (M + 1)
inv[M] = pow(fact[M], MOD - 2, MOD)
for i in range(M, 0, -1):
    inv[i - 1] = inv[i] * i % MOD

total = 0
for k in range(N + 1):
    comb = fact[N] * inv[k] % MOD * inv[N - k] % MOD
    # P(M-k, N-k) = (M-k)! ÷ (M-N)!
    term = comb * fact[M - k] % MOD * inv[M - N] % MOD
    total += -term if k % 2 == 1 else term
print(total * fact[M] % MOD * inv[M - N] % MOD)
```

計算量：O(M)

## 間違えやすいところ

- 場所ごとに (M−1) 通りと数えると、「B の中は全部違う」の条件に合いません。

## 覚えておきたいこと

「1つもない」は、**0か所 − 1か所 + 2か所 − ...** の包除原理。
