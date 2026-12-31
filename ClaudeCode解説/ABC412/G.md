# ABC412 G - Degree Harmony

[問題ページ](https://atcoder.jp/contests/abc412/tasks/abc412_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：頂点を A_i 個に分けて、完全マッチングの重みを行列式で求める**

## 問題の要約

単純なグラフから辺をいくつか選び、どの頂点 i も、「選んだ辺の本数 d_i が A_i 以下で、A_i と偶奇が同じ」になるようにします。選ぶ辺の最小の本数を求めてください（できなければ −1）。

- N ≤ 150、A の合計 ≤ 150

## 考え方

### 完全マッチングに直す

頂点 i を A_i 個の**小さい頂点**に分けます。

- 辺 (u, v) を選ぶことは、u の小さい頂点の1つと、v の小さい頂点の1つを組にすること（コスト 1）
- 余った小さい頂点は、**同じ i の中で2つずつ組**にする（コスト 0）。余りが偶数なので、必ず組にできる

すると、「全部の小さい頂点を2つずつ組にする（**完全マッチング**）ときの、コストの最小」になります。同じ辺を2回使うと、使わずに同じ i の中で組にする方が安いので、気にしなくてよいです。

### 行列式を使う

これは白と黒に分けられない、一般のグラフの重み付きマッチングです。専用のアルゴリズムはとても長いので、**行列式**を使う方法で解きます。

小さい頂点 i < j を結べるとき、でたらめな数 r を選んで、行列に `M[i][j] = r x^{コスト}`、`M[j][i] = −r x^{コスト}` と書きます（**タット行列**）。この行列の行列式は x の多項式で、

- 完全マッチングがなければ 0
- あれば、（ほぼ確実に）一番低い次数が `2 × （コストの最小）`

という性質があります。

### 行列式の多項式を求める

`M(x) = P + x Q` の形です。でたらめな数 c を選んで `K = P + cQ` とし、K の逆行列を使うと、

```
det M(x) = det K × det( I + (x − c) K^{-1} Q )
```

右の行列式は、`K^{-1} Q` の**特性多項式**から分かります。行列を「ヘッセンベルグ形」（対角線の1つ下より下が全部 0）に直すと、O(n³) で計算できます。最後に、x − c の多項式を x の多項式に直して、0 でない一番低い次数を探します。

n ≤ 150 なので、numpy を使えばすぐに終わります。とても難しい問題なので、「一般のグラフのマッチングは、行列式でも解ける」ことだけ覚えておけば十分です。

## 小さい例で確認

入力
```text
4 4
1 1 2 2
1 2
1 3
2 4
3 4
```

出力
```text
1
```

1−2 を選ぶと、次数は 1, 1, 0, 0 です。

## コード

```python
import sys
import random
import numpy as np

MOD = 998244353


def solve(K, Q):  # K X = Q となる X を求める（できなければ None）
    n = len(K)
    A = np.concatenate((K, Q), axis=1) % MOD
    for i in range(n):
        rows = np.flatnonzero(A[i:, i])
        if len(rows) == 0:
            return None
        r = i + rows[0]
        if r != i:
            A[[i, r]] = A[[r, i]]
        A[i] = A[i] * pow(int(A[i, i]), -1, MOD) % MOD
        f = A[:, i].copy()
        f[i] = 0
        A = (A - f[:, None] * A[i]) % MOD
    return A[:, n:]


def characteristic(A):  # det(t I - A) の係数（次数の低い順）
    n = len(A)
    A = A.copy()
    for i in range(n - 2):  # ヘッセンベルグ形に直す
        rows = np.flatnonzero(A[i + 1:, i])
        if len(rows) == 0:
            continue
        r = i + 1 + rows[0]
        if r != i + 1:
            A[[i + 1, r]] = A[[r, i + 1]]
            A[:, [i + 1, r]] = A[:, [r, i + 1]]
        f = A[i + 2:, i] * pow(int(A[i + 1, i]), -1, MOD) % MOD
        A[i + 2:] = (A[i + 2:] - f[:, None] * A[i + 1]) % MOD
        A[:, i + 1] = (A[:, i + 1] + (A[:, i + 2:] * f % MOD).sum(axis=1)) % MOD
    p = [np.zeros(n + 1, dtype=np.int64)]
    p[0][0] = 1
    for i in range(n):
        new = np.roll(p[i], 1)
        new = (new - int(A[i, i]) * p[i]) % MOD
        t = 1
        for j in range(i - 1, -1, -1):
            t = t * int(A[j + 1, j]) % MOD
            new = (new - int(A[j, i]) * t % MOD * p[j]) % MOD
        p.append(new)
    return [int(x) for x in p[n]]


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M = data[0], data[1]
    A = data[2:2 + N]
    owner = [i for i in range(N) for _ in range(A[i])]
    n = len(owner)
    edges = set(zip(data[2 + N::2], data[3 + N::2]))
    P = np.zeros((n, n), dtype=np.int64)  # コスト 0
    Q = np.zeros((n, n), dtype=np.int64)  # コスト 1
    for i in range(n):
        for j in range(i + 1, n):
            r = random.randrange(1, MOD)
            if owner[i] == owner[j]:
                P[i, j], P[j, i] = r, MOD - r
            elif (owner[i] + 1, owner[j] + 1) in edges:
                Q[i, j], Q[j, i] = r, MOD - r
    c = random.randrange(1, MOD)
    X = solve(P + c * Q % MOD, Q)
    if X is None:
        print(-1)
        return
    # det(I + y X) = Σ (-1)^k（特性多項式の n-k 次の係数）y^k、y = x - c
    f = characteristic(X)[::-1]
    f = [(-a if k % 2 else a) % MOD for k, a in enumerate(f)]
    # y = x - c を代入して、x の多項式に直す
    result = [0]
    for a in reversed(f):
        new = [0] + result
        for i, x in enumerate(result):
            new[i] = (new[i] - c * x) % MOD
        new[0] = (new[0] + a) % MOD
        result = new
    k = 0
    while result[k] == 0:
        k += 1
    print(k // 2)


main()
```

計算量：O(n³)（n は A の合計）

## 間違えやすいところ

- 「A_i 以下で偶奇が同じ」は、余りを2つずつ組にできる、という条件です。

## 覚えておきたいこと

次数の条件は、**頂点を分けて完全マッチング**に直す。一般のグラフのマッチングには、でたらめな数を使う行列式の方法がある。
