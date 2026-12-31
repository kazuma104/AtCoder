# ABC214 G - Three Permutations

[問題ページ](https://atcoder.jp/contests/abc214/tasks/abc214_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：だめな場所を選ぶ包除原理**

## 問題の要約

順列 p, q があります。全部の i で `r_i ≠ p_i` かつ `r_i ≠ q_i` となる順列 r は何通りありますか（mod 10^9+7）。

- N ≤ 3000

## 考え方

### 包除原理

「だめな条件を k か所で破る」方法の数を `bad[k]` とすると、残りの N−k か所は自由なので、

```
答え = Σ (−1)^k × bad[k] × (N−k)!
```

`bad[k]` は、「場所 i に p_i か q_i を入れる」ことを、k か所で、同じ数を使わずに決める方法の数です。

### グラフで考える

値 p_i と q_i を、場所 i という辺で結びます。どの値も p に1回、q に1回出てくるので、グラフはいくつかの**輪**になります。

長さ n の輪では、「場所」と「値」が交互に 2n 個並んだ円になっています。場所と隣の値を組にするのは、**円の 2n 本の線から、隣り合わない k 本を選ぶ**ことです。これは

```
2n ÷ (2n − k) × C(2n − k, k) 通り
```

です。n = 1（p_i = q_i）のときだけは、線が1本なので、0か所が1通り、1か所が1通りです。

輪ごとの数を、多項式の掛け算で組み合わせれば `bad` が求まります。

## 小さい例で確認

入力
```text
3
1 2 3
2 3 1
```

出力
```text
1
```

r = (3, 1, 2) だけです。

## コード

```python
N = int(input())
P = list(map(int, input().split()))
Q = list(map(int, input().split()))
MOD = 10**9 + 7

fact = [1] * (2 * N + 1)
for i in range(1, 2 * N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [pow(f, MOD - 2, MOD) for f in fact]


def comb(n, r):
    return fact[n] * inv[r] % MOD * inv[n - r] % MOD


def cycle(n):
    if n == 1:
        return [1, 1]
    result = []
    for k in range(n + 1):
        # 2n / (2n-k) × C(2n-k, k)
        result.append(2 * n * pow(2 * n - k, MOD - 2, MOD) * comb(2 * n - k, k) % MOD)
    return result


to = dict(zip(P, Q))
bad = [1]
seen = set()
for start in P:
    n = 0
    v = start
    while v not in seen:  # 輪を1周する
        seen.add(v)
        v = to[v]
        n += 1
    if n > 0:
        c = cycle(n)
        new = [0] * (len(bad) + n)
        for i, x in enumerate(bad):
            for j, y in enumerate(c):
                new[i + j] = (new[i + j] + x * y) % MOD
        bad = new

print(sum((-1)**k * b * fact[N - k] for k, b in enumerate(bad)) % MOD)
```

計算量：O(N²)

## 間違えやすいところ

- 同じ場所に p_i と q_i の両方を入れることも、同じ値を2か所に入れることもできません。どちらも「隣り合う線」になります。

## 覚えておきたいこと

「〜でない」順列は、**破る場所を選ぶ包除原理**。構造が輪なら公式が使える。
