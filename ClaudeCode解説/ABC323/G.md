# ABC323 G - Inversion of Tree

[問題ページ](https://atcoder.jp/contests/abc323/tasks/abc323_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行列木定理と、固有多項式**

## 問題の要約

1〜N の順列 P があります。N 頂点の木のうち、「辺 (u, v)（u < v）で `P_u > P_v` となるもの」がちょうど K 本あるものの個数を、K = 0〜N−1 について求めてください（998244353 で割った余り）。

- N ≤ 500

## 考え方

### 行列木定理

「`P_u > P_v` の辺」の重みを x、それ以外の辺の重みを 1 とします。すると、全部の木について、辺の重みの積を合計したものは、K 本の木の数が `x^K` の係数になった多項式です。

この合計は、**行列木定理**で、ある行列（ラプラシアン行列から1行1列を除いたもの）の行列式になります。

```
det( x A + B )      A は重み x の辺だけの行列、B は重み 1 の辺だけの行列
```

### 1つの行列の固有多項式に直す

`x = 1 + z` とおくと、`xA + B = zA + (A + B)` です。`A + B` は完全グラフの行列なので、

- `det(A + B) = N^{N−2}`
- 逆行列は `(I + J) ÷ N`（J は全部 1 の行列）

と分かっています。だから、`M = (A + B)^{−1} A` として、

```
det( xA + B ) = N^{N−2} × det( I + z M )
```

です。`det(I + zM)` は、M の**固有多項式**から求まります。

### 固有多項式

行列を、左右から同じ操作をして「ヘッセンベルグ形」（対角線の1つ下より下が全部 0）に変えます。この形なら、小さい行列から順に、固有多項式を O(N³) で計算できます。

最後に、z を x − 1 にもどします。

## 小さい例で確認

入力
```text
3
1 3 2
```

出力
```text
1 2 0
```

2 と 3 を結ぶ辺だけが条件に合い、それを含む木は2つです。

## コード

```python
import numpy as np

MOD = 998244353


def characteristic(M):  # det(xI - M) の係数（低い次数から）
    M = M.copy() % MOD
    n = len(M)
    for k in range(n - 2):  # ヘッセンベルグ形にする
        rows = np.flatnonzero(M[k + 1:, k])
        if len(rows) == 0:
            continue
        r = int(rows[0]) + k + 1
        if r != k + 1:
            M[[k + 1, r]] = M[[r, k + 1]]
            M[:, [k + 1, r]] = M[:, [r, k + 1]]
        inv = pow(int(M[k + 1, k]), MOD - 2, MOD)
        f = M[k + 2:, k] * inv % MOD
        M[k + 2:, k:] = (M[k + 2:, k:] - f[:, None] * M[k + 1, k:]) % MOD
        M[:, k + 1] = (M[:, k + 1] + (M[:, k + 2:] * f % MOD).sum(axis=1)) % MOD
    # p[i] = 左上の i × i の固有多項式
    p = np.zeros((n + 1, n + 1), dtype=np.int64)
    p[0, 0] = 1
    for i in range(n):
        p[i + 1, 1:] = p[i, :-1]
        p[i + 1] = (p[i + 1] - int(M[i, i]) * p[i]) % MOD
        c = 1
        factors = np.zeros(i, dtype=np.int64)
        for j in range(i - 1, -1, -1):
            c = c * int(M[j + 1, j]) % MOD
            factors[j] = c
        factors = factors * M[:i, i] % MOD
        if i:
            total = np.zeros(n + 1, dtype=np.int64)
            for s in range(0, i, 8):  # あふれないように 8 個ずつ足す
                total += (factors[s:s + 8, None] * p[s:min(s + 8, i)]).sum(axis=0) % MOD
            p[i + 1] = (p[i + 1] - total) % MOD
    return p[n]


N = int(input())
P = np.array(input().split(), dtype=np.int64)
i = np.arange(N)
edge = ((i[:, None] < i) & (P[:, None] > P)) | ((i[:, None] > i) & (P[:, None] < P))
A = -edge.astype(np.int64)
A[i, i] = edge.sum(axis=1)
A = A[1:, 1:]
M = (A + A.sum(axis=0)) % MOD * pow(N, MOD - 2, MOD) % MOD
n = N - 1
c = characteristic(M).tolist()
# det(I + zM) の z^k の係数 = (-1)^k × c[n - k]
q = [(-1) ** k * c[n - k] % MOD for k in range(n + 1)]
answer = [0] * (n + 1)
for x in reversed(q):  # z = x - 1 を代入する（ホーナー法）
    answer = [((answer[k - 1] if k else 0) - answer[k]) % MOD for k in range(n + 1)]
    answer[0] = (answer[0] + x) % MOD
scale = pow(N, N - 2, MOD)
print(*[a * scale % MOD for a in answer])
```

計算量：O(N³)

## 間違えやすいところ

- A 自身には逆行列がないことがあります。必ず逆行列のある A + B の方を使います。

## 覚えておきたいこと

「条件に合う辺が K 本の木の数」は、**行列木定理に x を入れて**、固有多項式で求める。
