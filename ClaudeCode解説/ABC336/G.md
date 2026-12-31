# ABC336 G - 16 Integers

[問題ページ](https://atcoder.jp/contests/abc336/tasks/abc336_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一筆書きの個数を数える（BEST の定理）**

## 問題の要約

0 と 1 の列 A（長さ N + 3）について、連続する4つの並び (i, j, k, l) が現れる回数 X_{ijkl} が全部与えられます。条件に合う列は何通りですか（998244353 で割った余り）。

- N ≤ 10^6

## 考え方

### 一筆書きにする

連続する3つの並び（8種類）を頂点とします。4つの並び `ijkl` は、頂点 `ijk` から `jkl` への矢印と見られます。すると、列 A は、**矢印 ijkl を X_{ijkl} 本ずつ、全部1回ずつ通る一筆書き**になります。

### BEST の定理

全部の頂点で「入る本数 = 出る本数」のとき、一筆書き（1周）の個数は、次の公式で求められます。

```
（根に向かう全域木の個数） × Π_v （出る本数 − 1）!
```

全域木の個数は、**行列式**で計算できます（行列木定理）。これは「1周」の個数で、最初の矢印を決めた1つの出発点からの一筆書きは、1周ごとに数えます。

### 始点と終点

始点 s と終点 t が違うときは、t から s への矢印を1本足すと、1周になります。足した矢印から始まる1周が、列とぴったり対応します。

始点と終点が同じ（全部の頂点で本数が等しい）ときは、始点になれる頂点 s を全部試し、`s から s への矢印`を1本足して、同じように数えます。

### 同じ矢印

同じ種類の矢印は区別しないので、最後に `Π X_{ijkl}!` で割ります。

矢印の出ていない頂点は除いて計算します。つながっていないときは、全域木の個数が 0 になるので、自然に 0 通りになります。

## 小さい例で確認

入力
```text
0 0 0 1 0 0 1 0 0 0 0 0 0 0 0 0
```

出力
```text
1
```

並び 0011 と 0110 が1回ずつなので、列は 0, 0, 1, 1, 0 だけです。

## コード

```python
MOD = 998244353
X = list(map(int, input().split()))
fact = [1]
for i in range(1, sum(X) + 2):
    fact.append(fact[-1] * i % MOD)


def determinant(A):
    n = len(A)
    A = [[x % MOD for x in row] for row in A]
    det = 1
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c]), -1)
        if p < 0:
            return 0
        if p != c:
            A[p], A[c] = A[c], A[p]
            det = -det
        det = det * A[c][c] % MOD
        inv = pow(A[c][c], MOD - 2, MOD)
        for r in range(c + 1, n):
            f = A[r][c] * inv % MOD
            for k in range(c, n):
                A[r][k] = (A[r][k] - f * A[c][k]) % MOD
    return det


edges = [[0] * 8 for _ in range(8)]
for e in range(16):  # 4 桁の 2 進数 ijkl : ijk -> jkl
    edges[e >> 1][e & 7] += X[e]


def count(s, t):  # s から始まり t で終わる一筆書き
    g = [row[:] for row in edges]
    g[t][s] += 1  # 終点から始点への矢印を足す
    out = [sum(row) for row in g]
    if any(out[v] != sum(g[u][v] for u in range(8)) for v in range(8)):
        return 0
    used = [v for v in range(8) if out[v] > 0]
    others = [v for v in used if v != s]
    # s に向かう全域木の個数
    L = [[(out[v] if u == v else 0) - g[v][u] for u in others] for v in others]
    ways = determinant(L)
    for v in used:
        ways = ways * fact[out[v] - 1] % MOD
    return ways


ans = sum(count(s, t) for s in range(8) for t in range(8))
for x in X:
    ans = ans * pow(fact[x], MOD - 2, MOD) % MOD
print(ans)
```

計算量：O(N + 8² × 8³)

## 間違えやすいところ

- 「最初の3文字」の場所まで含めて数えるので、始点が違えば別の列です。

## 覚えておきたいこと

「連続する k 個の並びの回数」が決まった列は、**k − 1 個の並びを頂点とする一筆書き**。
