# ABC482 G - Degree Harmony 2

[問題ページ](https://atcoder.jp/contests/abc482/tasks/abc482_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：乱数の行列のランクで、一般のマッチングを求める**

## 問題の要約

単純なグラフの辺をいくつか選びます。頂点 i につながる辺は A_i 本以下でなければなりません。選べる辺の最大の本数を求めてください。

- ΣA_i ≤ 500

## 考え方

どの頂点も 1 本以下（A_i = 1）なら、二部グラフとは限らないグラフの**最大マッチング**です。これには、次の有名な事実があります。

### 行列のランク

辺 (u, v) ごとに乱数 r を選び、`T[u][v] = r, T[v][u] = −r`、ほかを 0 とした行列 T を作ると、（ほぼ確実に）

```
T のランク = 2 × （最大マッチングの辺の本数）
```

### A_i 本まで使えるとき

頂点 i を、`A_i` 個に増やします。ただし、辺 (u, v) は1回しか使えないので、ただ増やすだけではだめです。

そこで、辺 (u, v) と「u の x 番目の写し」ごとに乱数を選び、u の写し x と、v の写し y の間の値を

```
（辺と x の乱数） × （辺と y の乱数）
```

とします。すると、1本の辺が作る部分は、行を何倍かしただけの同じ形（ランク 1）になるので、**1本の辺は1回分**にしかなりません。頂点 u の写しは A_u 個なので、A_u 本までしか使えません。

だから、やはり「ランク ÷ 2」が答えです。

### 計算

行列の大きさは 500 以下です。大きい素数で割った余りの世界で、掃き出し法を行います。numpy で行ごとにまとめて引けば、間に合います。

間違える確率は、とても小さいです（`500 ÷ 2^31` くらい）。

## 小さい例で確認

入力
```text
1
3 3
2 1 1
1 2
1 3
2 3
```

出力
```text
2
```

(1, 2) と (1, 3) を選べます。

## コード

```python
import sys
import numpy as np

MOD = (1 << 31) - 1


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    rng = np.random.default_rng()
    p = 1
    for _ in range(int(data[0])):
        N, M = int(data[p]), int(data[p + 1])
        A = data[p + 2:p + 2 + N]
        edges = data[p + 2 + N:p + 2 + N + 2 * M].reshape(M, 2) - 1
        p += 2 + N + 2 * M
        sign = np.zeros((N, N), dtype=np.int64)
        sign[edges[:, 0], edges[:, 1]] = 1
        sign[edges[:, 1], edges[:, 0]] = -1
        owner = np.repeat(np.arange(N), A)  # 写しが、どの頂点のものか
        S = len(owner)
        # noise[x][v] = 写し x と、相手の頂点 v への辺の乱数
        noise = rng.integers(1, MOD, (S, N))[:, owner]
        T = noise * noise.T % MOD * sign[owner][:, owner] % MOD
        rank = 0
        for j in range(S):
            rows = np.flatnonzero(T[rank:, j])
            if len(rows) == 0:
                continue
            i = rank + int(rows[0])
            if i != rank:
                T[[rank, i]] = T[[i, rank]]
            pivot = T[rank, j:] * pow(int(T[rank, j]), -1, MOD) % MOD
            rest = T[rank + 1:, j:]
            rest -= rest[:, :1] * pivot  # 2^62 くらいまでなので、あふれない
            rest %= MOD
            rank += 1
        print(rank // 2)


main()
```

計算量：O((ΣA)³)

## 間違えやすいところ

- 写しごとに、ばらばらの乱数を (x, y) に置くと、同じ辺を2回使えてしまいます。

## 覚えておきたいこと

一般のグラフのマッチングは、**乱数で作った、反対称な行列のランク**で求まる。1つの辺は、ランク 1 の部分にする。
