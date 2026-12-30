# ABC306 Ex - Balance Scale

[問題ページ](https://atcoder.jp/contests/abc306/tasks/abc306_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番軽いグループを取り除いていく**

## 問題の要約

N 個のおもりのうち、M 組の重さをくらべて、>, =, < の列を作ります。ありえる結果は何通りですか（998244353 で割った余り）。

- N ≤ 17

## 考え方

くらべる2つを辺で結んだグラフを考えます。`f(S)` = 頂点の集合 S だけを見たときの、ありえる結果の数、とします。

### 一番軽いグループ

「=」でつながったものを1つのグループと考えます。結果に矛盾がなければ、「自分より軽いものと、くらべられていないグループ」（**源**）が必ず1つ以上あります。

源を取り除いた残りの結果は f で数えられます。しかし、源がいくつもあるときに、何度も数えてしまいます。

### 包除原理

源のグループをいくつか選び、その頂点の集合を T とします。源同士は辺で結ばれないので、T を元のグラフで見たときの**連結成分の個数 c(T)** が、選んだ源の個数になります。だから、

```
f(S) = Σ_{T ⊆ S, T は空でない} (−1)^(c(T)+1) × f(S − T)
```

と計算できます。

### 速く計算する

そのまま計算すると `3^17` = 約1.3億回です。これは、集合を2つに分けて掛ける計算（**部分集合畳み込み**）の形なので、「集合の大きさ」ごとに分けて、`2^17 × 17²` 回で計算します。大きさの小さい順に f を決めていきます。

## 小さい例で確認

入力
```text
3 3
1 2
2 3
1 3
```

出力
```text
13
```

3つの重さの順番の付け方（同じ重さもあり）は 13 通りです。

## コード

```python
import numpy as np


def main():
    MOD = 998244353
    N, M = map(int, input().split())
    adjacent = [0] * N
    for _ in range(M):
        a, b = map(int, input().split())
        adjacent[a - 1] |= 1 << (b - 1)
        adjacent[b - 1] |= 1 << (a - 1)
    full = 1 << N
    # 連結成分の個数の偶奇から、g(T) = (-1)^(c(T)+1)
    near = [0] * full  # T の頂点の隣を全部合わせたもの
    sign = [-1] * full
    for T in range(1, full):
        low = T & -T
        near[T] = near[T ^ low] | adjacent[low.bit_length() - 1]
        part = low  # 一番小さい頂点の連結成分
        while True:
            more = part | near[part] & T
            if more == part:
                break
            part = more
        sign[T] = -sign[T ^ part]
    g = np.array(sign, dtype=np.int64)
    size = np.zeros(full, dtype=np.int64)
    for i in range(N):
        size += np.arange(full) >> i & 1

    def zeta(a):  # 部分集合の合計
        for i in range(N):
            t = a.reshape(-1, 2, 1 << i)
            t[:, 1] += t[:, 0]
        return a % MOD

    def mobius(a):
        for i in range(N):
            t = a.reshape(-1, 2, 1 << i)
            t[:, 1] -= t[:, 0]
        return a % MOD

    G = [zeta(np.where(size == k, g, 0)) for k in range(N + 1)]
    f = np.where(size == 0, 1, 0)
    F = [zeta(f.copy())]
    for k in range(1, N + 1):
        total = np.zeros(full, dtype=np.int64)
        for j in range(1, k + 1):
            total = (total + G[j] * F[k - j]) % MOD
        f = np.where(size == k, mobius(total), 0)
        F.append(zeta(f.copy()))
    print(int(f[-1]))


main()
```

計算量：O(2^N N²)

## 間違えやすいところ

- 空の集合では、結果は1通り（何もくらべない）です。

## 覚えておきたいこと

矛盾のない向き付けの数は、**源をいくつか選んで取り除く包除原理**。集合を分ける計算は部分集合畳み込みで速くなる。
