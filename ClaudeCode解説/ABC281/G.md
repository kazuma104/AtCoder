# ABC281 G - Farthest City

[問題ページ](https://atcoder.jp/contests/abc281/tasks/abc281_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：距離ごとの層を1つずつ増やす**

## 問題の要約

N 頂点の連結なグラフで、頂点 1 からの最短距離が、頂点 N だけ一番遠い（ほかの全部の頂点より真に遠い）ものの個数を、M で割った余りを求めてください。

- N ≤ 500、M は素数とは限らない

## 考え方

頂点を、頂点1からの距離で**層**に分けます。

```
層0：頂点1だけ、層1、層2、…、最後の層：頂点Nだけ
```

`dp[i][k]` = 今までに i 個の頂点を使っていて、最後の層が k 個の頂点のときの、個数、とします。

次の層に j 個の頂点を置くとき、

- どの頂点を使うか：残りの `N − 1 − i` 個（頂点 N 以外）から j 個 → `C(N − 1 − i, j)`
- 前の層との辺：j 個のそれぞれが、前の層の k 個の**少なくとも1つ**とつながる → `(2^k − 1)^j`
- 同じ層の中の辺：自由 → `2^(j(j−1)/2)`

2つ以上前の層とは、つながりません（つながると距離が短くなる）。

最後に、頂点 N を1個だけの層として置きます。`Σ_k dp[N − 1][k] × (2^k − 1)` が答えです。

M が素数でなくてもよいように、二項係数はパスカルの三角形で作ります。

## 小さい例で確認

入力
```text
4 1000000000
```

出力
```text
8
```

1−2−3−4 と 1−3−2−4 の2通りと、1 から 2, 3 の両方へつながる形（2, 3 の間の辺が2通り × N へのつなぎ方3通り）で、2 + 6 = 8 です。

## コード

```python
import numpy as np

N, M = map(int, input().split())
comb = np.zeros((N + 1, N + 1), dtype=np.int64)
comb[:, 0] = 1
for i in range(1, N + 1):
    comb[i, 1:] = (comb[i - 1, 1:] + comb[i - 1, :-1]) % M
# link[k][j] = (2^k - 1)^j
base = np.array([(pow(2, k, M) - 1) % M for k in range(N + 1)], dtype=np.int64)
link = np.ones((N + 1, N + 1), dtype=np.int64)
for j in range(1, N + 1):
    link[:, j] = link[:, j - 1] * base % M
inside = np.array([pow(2, j * (j - 1) // 2, M) for j in range(N + 1)], dtype=np.int64)

dp = np.zeros((N + 1, N + 1), dtype=np.int64)
dp[1, 1] = 1
for i in range(1, N - 1):  # i 個使った状態から配る
    rest = N - 1 - i
    j = np.arange(1, rest + 1)
    ways = (dp[i, 1:i + 1, None] * link[1:i + 1, 1:rest + 1] % M).sum(axis=0) % M
    ways = ways * comb[rest, j] % M * inside[j] % M
    dp[i + j, j] = (dp[i + j, j] + ways) % M
print(int((dp[N - 1] * base % M).sum() % M))
```

計算量：O(N³)

## 間違えやすいところ

- 前の層との辺が1本もない頂点は、その層に入れません。だから `2^k` から1を引きます。

## 覚えておきたいこと

最短距離で数えるグラフは、**距離の層を1つずつ増やす DP**。
