# ABC308 Ex - Make Q

[問題ページ](https://atcoder.jp/contests/abc308/tasks/abc308_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：頂点を1つ除いた最短距離を、分割して求める**

## 問題の要約

重み付きのグラフの辺を何本か黒く塗って、「Q」の形（1つの輪と、輪の頂点から外の頂点へ出る1本の辺）を作ります。最小の費用を求めてください（無理なら −1）。

- N ≤ 300

## 考え方

### 枝分かれの頂点を決める

輪の上で、外への辺が出ている頂点を v とします。v の隣から、違う3つの頂点 a, b, c を選び、

```
w(v,a) + w(v,b) + w(v,c) + （v を通らない a から b への最短距離）
```

を最小にします。

a から b への最短の道が、c を通ってしまっても大丈夫です。そのときは、`v → a → … → c → v` という小さい輪と、辺 (v, b) で、もっと安い Q の形ができるからです。

a と b を決めれば、c は「a, b 以外で、v からの辺が一番安いもの」です。v ごとに安い辺を3本覚えておけば済みます。

### v を通らない最短距離

全部の v について、「v を除いたグラフの全点間の距離」が必要です。毎回ワーシャル–フロイド法を行うと `N^4` です。

そこで、**分割統治**を使います。「区間 [l, r) の頂点だけ、まだ途中の点として使っていない」状態から、

- 右半分の頂点を使えるようにして、左半分へ進む
- 左半分の頂点を使えるようにして、右半分へ進む

を繰り返し、区間が1頂点 v になったら、v だけを使っていない距離表ができています。頂点を使えるようにする回数は、全部で約 `N log N` 回で、1回は numpy の `N²` の計算1つです。

## 小さい例で確認

入力
```text
5 6
1 2 6
2 3 4
1 3 5
1 5 3
2 5 2
3 4 1
```

出力
```text
15
```

輪 1-2-3（6 + 4 + 5 = 15）と辺 (3,4) では 16 です。輪 1-3-2-5（5 + 4 + 2 + 3 = 14）と辺 (3,4) なら 15 で、これが最小です。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M = data[0], data[1]
    INF = 10**9
    W = np.full((N, N), INF, dtype=np.int64)
    for i in range(M):
        a, b, c = data[2 + 3 * i:5 + 3 * i]
        W[a - 1, b - 1] = W[b - 1, a - 1] = c
    best = INF

    def check(v, D):  # D = v を通らない最短距離
        nonlocal best
        w = W[v]
        order = np.argsort(w, kind="stable")[:3].tolist()
        x, y, z = order
        # third[a, b] = a, b 以外で一番安い辺
        third = np.full((N, N), w[x])
        third[x, :] = third[:, x] = w[y]
        third[x, y] = third[y, x] = w[z]
        total = D + w[:, None] + w[None, :] + third
        np.fill_diagonal(total, INF)
        best = min(best, int(total.min()))

    def use(D, l, r):  # 頂点 l 〜 r-1 を途中の点として使えるようにする
        D = D.copy()
        for k in range(l, r):
            np.minimum(D, D[:, k:k + 1] + D[k:k + 1, :], out=D)
        return D

    def solve(l, r, D):
        if r - l == 1:
            check(l, D)
            return
        m = (l + r) // 2
        solve(l, m, use(D, m, r))
        solve(m, r, use(D, l, m))

    solve(0, N, W)
    print(best if best < INF else -1)


main()
```

計算量：O(N³ log N)

## 間違えやすいところ

- 輪の頂点は3つ以上必要です。a ≠ b としていれば、自然にそうなります。

## 覚えておきたいこと

「1つだけ除いた計算」を全部求めるには、**半分ずつ加えながら分ける分割統治**が使える。
