# ABC386 G - Many MST

[問題ページ](https://atcoder.jp/contests/abc386/tasks/abc386_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重み t 以下の辺だけのグラフの、つながった部分の数**

## 問題の要約

N 頂点の、全部の頂点の間に辺がある（完全）グラフの辺に、1〜M の重みを付けます。M^{N(N−1)/2} 通りの全部について、最小全域木の重みを合計してください（998244353 で割った余り）。

- N, M ≤ 500

## 考え方

### 重みの合計を、つながった部分の数に直す

クラスカル法で考えます。重み t 以下の辺だけを使ったとき、グラフが c_t 個の部分に分かれているなら、最小全域木には、重みが t より大きい辺が `c_t − 1` 本あります。だから、

```
最小全域木の重み = Σ_{t=0}^{M−1} (c_t − 1)
```

です。t ごとに、c_t の合計を求めればよいです。

### つながった部分の数の合計

t を決めます。k 個の頂点の間の辺の重みの付け方のうち、「重み t 以下の辺だけで、全体がつながっている」ものを `conn[k]` 通りとします。

```
conn[k] = M^{k(k−1)/2} − Σ_{j<k} C(k−1, j−1) conn[j] × (M − t)^{j(k−j)} × M^{(k−j)(k−j−1)/2}
```

（頂点 1 を含む部分が j 個の場合を引く。部分と外の間の辺は、全部 t より大きい。）

c_t の合計は、「ある k 個が、1つの部分になっている」場合の数を、全部の選び方について足せばよく、

```
Σ_k C(N, k) conn[k] × (M − t)^{k(N−k)} × M^{(N−k)(N−k−1)/2}
```

です。

全部で `M × N² ÷ 2` = 6250万回なので、t についてまとめて numpy で計算します。`(M − t)^{j(k−j)}` は、k が1増えるごとに `(M − t)^j` を掛けて直します。

## 小さい例で確認

入力
```text
2 2
```

出力
```text
3
```

1本の辺の重みは 1 か 2 なので、合計 3 です。

## コード

```python
import numpy as np

MOD = 998244353
N, M = map(int, input().split())
C = np.zeros((N + 1, N + 1), dtype=np.int64)
C[:, 0] = 1
for i in range(1, N + 1):
    C[i, 1:] = (C[i - 1, 1:] + C[i - 1, :-1]) % MOD
free = np.array([pow(M, k * (k - 1) // 2, MOD) for k in range(N + 1)], dtype=np.int64)
big = M - np.arange(M)  # t より大きい重みの個数
powers = np.ones((N + 1, M), dtype=np.int64)  # powers[j] = big^j
for j in range(1, N + 1):
    powers[j] = powers[j - 1] * big % MOD
conn = np.zeros((N + 1, M), dtype=np.int64)
cut = np.ones((N + 1, M), dtype=np.int64)  # cut[j] = big^{j(k-j)}
for k in range(1, N + 1):
    # k-1 のときの cut[1..k-1] に big^j を掛けて、k のときの値にする
    cut[1:k] = cut[1:k] * powers[1:k] % MOD
    bad = 0
    if k > 1:
        ways = C[k - 1, :k - 1] * free[k - 1:0:-1] % MOD
        bad = (conn[1:k] * cut[1:k] % MOD * ways[:, None] % MOD).sum(axis=0)
    conn[k] = (free[k] - bad) % MOD
ways = C[N, 1:] * free[N - 1::-1] % MOD
total = int((conn[1:] * cut[1:] % MOD * ways[:, None] % MOD).sum())
print((total - M * int(free[N])) % MOD)
```

計算量：O(M N²)

## 間違えやすいところ

- t = 0 のとき、辺は1本もないので、つながった部分は N 個です。

## 覚えておきたいこと

最小全域木の重みは、**「t 以下の辺だけのときの、つながった部分の数 − 1」の合計**。
