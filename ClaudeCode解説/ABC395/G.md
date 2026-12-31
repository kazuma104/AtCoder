# ABC395 G - Minimum Steiner Tree 2

[問題ページ](https://atcoder.jp/contests/abc395/tasks/abc395_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：決まった K 点のシュタイナー木を、先に計算**

## 問題の要約

N 頂点の完全グラフ（辺に重みがある）と、質問 (s, t) があります。頂点 1〜K と s, t を全部含む、つながったグラフの、重みの合計の最小を答えてください。

- N ≤ 80、K ≤ 8、Q ≤ 5000

## 考え方

決まった頂点をつなぐ最小の木を**シュタイナー木**といい、頂点の集合のビット DP で求められます。

まず、ワーシャル・フロイド法で、全部の組の最短距離 `d[u][v]` を求めておきます。

### 1〜K だけの DP

`g[S][v]` = S（1〜K の部分集合）の頂点と v をつなぐ、最小の重み

1. v で2つの木を合わせる：`g[T][v] + g[S − T][v]`
2. v から別の頂点へのばす：`g[S][u] + d[u][v]`

### s も含む DP

`f[S][s][v]` = S と s と v をつなぐ、最小の重み。最初は `f[空][s][v] = d[s][v]` です。

1. `g[T][v] + f[S − T][s][v]`（T は空でない）
2. `f[S][s][u] + d[u][v]`

答えは `f[全部][s][t]` です。

s ごとの計算は、numpy で 80 個まとめて行います。T と S の組は `3^8 = 6561` 通りなので、全部で `6561 × 80 × 80` ≒ 4200万、2 は `256 × 80³` ≒ 1億3千万です。

## 小さい例で確認

入力
```text
5 2
0 395 395 395 1
395 0 395 395 1
395 395 0 395 1
395 395 395 0 1
1 1 1 1 0
3
3 4
3 5
4 5
```

出力
```text
4
3
3
```

頂点 5 を通ると、どれも重み 1 でつながります。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, K = int(data[0]), int(data[1])
d = data[2:2 + N * N].reshape(N, N).copy()
for k in range(N):
    d = np.minimum(d, d[:, k:k + 1] + d[k:k + 1])


def extend(a):  # a[..., u] + d[u][v] の、u についての最小
    result = a.copy()
    for u in range(N):
        np.minimum(result, a[:, u:u + 1] + d[u], out=result)
    return result


g = [None] * (1 << K)
f = [None] * (1 << K)
f[0] = d
for S in range(1, 1 << K):
    if S & (S - 1) == 0:
        g[S] = d[S.bit_length() - 1:S.bit_length()]
    else:
        best = None
        T = (S - 1) & S
        while T:
            if T > S ^ T:  # 同じ分け方を 2 回試さない
                x = g[T] + g[S ^ T]
                best = x if best is None else np.minimum(best, x)
            T = (T - 1) & S
        g[S] = extend(best)
    best = None
    T = S
    while T:
        x = g[T] + f[S ^ T]
        best = x if best is None else np.minimum(best, x)
        T = (T - 1) & S
    f[S] = extend(best)
p = 3 + N * N
s, t = data[p::2] - 1, data[p + 1::2] - 1
print("\n".join(map(str, f[-1][s, t].tolist())))
```

計算量：O(3^K N² + 2^K N³ + Q)

## 間違えやすいところ

- 質問ごとに K + 2 点の DP をすると、5000 回では間に合いません。

## 覚えておきたいこと

決まった点をつなぐ最小の木は、**「集合と、はしの頂点」の DP**。共通の部分は先に計算しておく。
