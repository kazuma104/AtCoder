# ABC411 G - Count Cycles

[問題ページ](https://atcoder.jp/contests/abc411/tasks/abc411_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：通った頂点の集合と、今いる頂点の DP**

## 問題の要約

N 頂点、M 辺のグラフ（同じ2点の間に何本も辺があってよい）の、サイクルの個数を 998244353 で割った余りで求めてください。

- N ≤ 20、M ≤ 2×10^5

## 考え方

2点の間の辺の本数を `c[u][v]` とします。サイクルの個数は、頂点の回り方ごとに、本数を掛けたものの合計です。

### DP

サイクルの出発点を、「通る頂点の中で一番番号が大きいもの」と決めます。

`dp[S][v]` = 集合 S の一番大きい頂点から出発し、S の頂点をちょうど1回ずつ通って、今 v にいる道の個数

頂点 v を加えるのは、S の一番大きい頂点より**小さい** v だけにします。すると、出発点は集合から分かるので、別に持たなくてよいです。

最後に、v から出発点にもどる辺を掛けて足します。3頂点以上のサイクルは、右回りと左回りで2回数えるので、2 で割ります。

2頂点のサイクルは、同じ2点の間の違う辺2本なので、`c (c − 1) ÷ 2` 個です。

### まとめて計算

`2^20 × 20 × 20` = 4億回になるので、頂点の個数が同じ集合をまとめて、numpy で計算します。

## 小さい例で確認

入力
```text
4 6
1 2
2 3
3 4
1 4
1 3
1 2
```

出力
```text
6
```

1−2 の辺が2本あるので、1,2,3 の輪が 2 個、1,3,4 の輪が 1 個、4頂点の輪が 2 個、1−2 の往復が 1 個です。

## コード

```python
import sys
import numpy as np

MOD = 998244353
data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = int(data[0]), int(data[1])
c = np.bincount((data[2::2] - 1) * N + data[3::2] - 1, minlength=N * N).reshape(N, N)
c = c + c.T
sets = np.arange(1 << N)
number = np.zeros(1 << N, dtype=np.int8)  # 頂点の個数
top = np.zeros(1 << N, dtype=np.int8)  # 一番大きい頂点
for v in range(N):
    number[1 << v:2 << v] = number[:1 << v] + 1
    top[1 << v:2 << v] = v
dp = np.zeros((1 << N, N), dtype=np.int64)
for v in range(N):
    dp[1 << v, v] = 1
twice = 0  # 3 頂点以上のサイクルの 2 倍
for k in range(1, N + 1):
    S = np.flatnonzero(number == k)
    step = dp[S] @ c % MOD  # step[S][v] = S から v へ進む道の個数
    if k >= 3:
        twice += int(step[np.arange(len(S)), top[S]].sum())
    if k < N:
        t = top[S]
        for v in range(N - 1):
            ok = np.flatnonzero((S >> v & 1 == 0) & (t > v))
            dp[S[ok] | 1 << v, v] = step[ok, v]
two = sum(int(x) * (int(x) - 1) // 2 for x in c[np.triu_indices(N)])
print((twice * (MOD + 1) // 2 + two) % MOD)
```

計算量：O(2^N N²)

## 間違えやすいところ

- 2頂点のサイクルは、同じ辺を往復するものを数えてはいけません。

## 覚えておきたいこと

サイクルの数え上げは、**出発点を「一番大きい頂点」に決めて**、集合と今いる頂点の DP。
