# ABC327 G - Many Good Tuple Problems

[問題ページ](https://atcoder.jp/contests/abc327/tasks/abc327_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二部グラフを、辺の数ごとに数える**

## 問題の要約

長さ M の列の組 (A, B)（値は 1〜N）のうち、D 問題の条件（N 個の値を2色に塗り分けて、全部の i で A_i と B_i の色が違うようにできる）を満たすものは何通りですか（998244353 で割った余り）。

- N ≤ 30、M ≤ 10^9

## 考え方

### 使う辺の集合で分ける

(A_i, B_i) を辺と見ると、使った辺の集合（同じ辺は1つと数える）が、**二部グラフ**であればよいです。

二部グラフで、辺がちょうど k 本のものの個数を f(k) とします。M 回で、k 本の辺を全部1回以上使う方法は、

```
surj(k) = Σ_j (−1)^{k−j} C(k, j) j^M    （包除原理）
```

通りで、辺ごとに向きが2通りあるので、答えは `Σ_k f(k) × surj(k) × 2^M` です。辺の数は、多くても `15 × 15` = 225 本です。

### 二部グラフの個数

「2色で塗った上で、違う色の間に辺を引いたもの」は簡単に数えられます。n 頂点のうち a 個を白にすると、

```
g_n(k) = Σ_a C(n, a) × C(a(n − a), k)
```

です。ただし、連結成分が s 個の二部グラフは、塗り方が 2^s 通りあるので、2^s 回ずつ数えられています。

ここで、「二部グラフを2つ並べたもの」を考えると、連結成分ごとにどちらに入れるかで、ちょうど 2^s 通りです。つまり、

```
g_n = Σ_i C(n, i) × f_i × f_{n−i}
```

が成り立ちます。これを f_n について解けば、小さい n から順に f が求まります。

## 小さい例で確認

入力
```text
3 1
```

出力
```text
6
```

A_1 ≠ B_1 であればよいので、3 × 2 通りです。

## コード

```python
import numpy as np

N, M = map(int, input().split())
MOD = 998244353
E = N * N // 4
C = [[0] * (E + 1) for _ in range(E + 1)]
for i in range(E + 1):
    C[i][0] = 1
    for j in range(1, i + 1):
        C[i][j] = (C[i - 1][j - 1] + C[i - 1][j]) % MOD
C_table = np.array(C, dtype=np.int64)


def comb(n, k):
    return C[n][k] if n <= E else (1 if k in (0, n) else n)


def multiply(f, g):  # 辺の数についての掛け算
    h = np.zeros(E + 1, dtype=np.int64)
    for i in np.flatnonzero(f).tolist():
        h[i:] = (h[i:] + int(f[i]) * g[:E + 1 - i]) % MOD
    return h


f = [np.zeros(E + 1, dtype=np.int64)]
f[0][0] = 1
half = (MOD + 1) // 2
for n in range(1, N + 1):
    g = np.zeros(E + 1, dtype=np.int64)
    for a in range(n + 1):
        g = (g + comb(n, a) * C_table[a * (n - a)]) % MOD
    for i in range(1, n):
        g = (g - comb(n, i) * multiply(f[i], f[n - i])) % MOD
    f.append(g * half % MOD)
power = [pow(j, M, MOD) for j in range(E + 1)]
ans = 0
for k in range(1, E + 1):
    ways = sum((-1) ** (k - j) * C[k][j] * power[j] for j in range(k + 1))
    ans += int(f[N][k]) * ways
print(ans * pow(2, M, MOD) % MOD)
```

計算量：O(N² E² ) を numpy で計算（E = N²/4）

## 間違えやすいところ

- 同じ辺を何度使ってもよいので、「ちょうど k 種類の辺を使う」方法を数えます。

## 覚えておきたいこと

2色の塗り方の数の重なりは、**「2つ並べたもの」の式**から逆算できる。
