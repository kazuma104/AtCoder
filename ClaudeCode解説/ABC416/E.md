# ABC416 E - Development

[問題ページ](https://atcoder.jp/contests/abc416/tasks/abc416_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：空港の頂点を1つ作り、辺が増えるたびに表を直す**

## 問題の要約

N 個の街と道路、空港があります（空港のある街同士は T 時間で移動できる）。「道路を作る」「空港を作る」「全部の街の組の最短時間の合計を答える」を Q 回行ってください。

- N ≤ 500、Q ≤ 1000

## 考え方

### 空港

空港同士を全部結ぶと、辺が多くなります。そこで、仮の頂点「空」を1つ作り、空港のある街と「空」を、長さ `T ÷ 2` の辺で結びます。空港から空港へは、ちょうど T になります。半分が出ないように、全部の長さを **2倍** しておきます。

### 最短距離の表

最初の表は**ワーシャル・フロイド法**で求めます。

### 辺が1本増えたとき

長さ w の辺 (u, v) が増えたとき、変わるのは、その辺を通る道だけです。だから、全部の (x, y) について、

```
d[x][y] = min( d[x][y], d[x][u] + w + d[v][y], d[x][v] + w + d[u][y] )
```

とすればよいです。1回が O(N²) なので、numpy で 1000 回行えます。空港を作るのも、街と「空」の間に辺を作るだけです。

## 小さい例で確認

入力
```text
4 1
1 4 10
2 25
1 2
7
3
2 4
3
1 2 3 15
3
1 1 3 10
3
```

出力
```text
140
120
310
210
```

最初は (1,4) が 10、(1,2) が 25、(2,4) が 35 で、行きと帰りを合わせて 140 です。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    INF = 1 << 50
    d = np.full((N + 1, N + 1), INF, dtype=np.int64)  # 0 番は「空」
    d[np.arange(N + 1), np.arange(N + 1)] = 0
    p = 2
    for _ in range(M):
        a, b, c = data[p:p + 3]
        p += 3
        if 2 * c < d[a, b]:
            d[a, b] = d[b, a] = 2 * c
    K, T = data[p], data[p + 1]
    for x in data[p + 2:p + 2 + K]:
        d[0, x] = d[x, 0] = T  # 2 倍しているので T
    p += 2 + K
    for k in range(N + 1):
        np.minimum(d, d[:, k, None] + d[k], out=d)

    def add(u, v, w):
        nonlocal d
        if w < d[u, v]:
            new = d[:, u, None] + (d[v] + w)
            d = np.minimum(d, np.minimum(new, new.T))

    Q = data[p]
    p += 1
    for _ in range(Q):
        if data[p] == 1:
            add(data[p + 1], data[p + 2], 2 * data[p + 3])
            p += 4
        elif data[p] == 2:
            add(0, data[p + 1], T)
            p += 2
        else:
            p += 1
            e = d[1:, 1:]
            print(int(e[e < INF].sum()) // 2)


main()
```

計算量：O(N³ + Q N²)

## 間違えやすいところ

- 着けない組は 0 として数えます。無限大は、足してもあふれない大きさにします。

## 覚えておきたいこと

「集まりのどこからどこへも同じ時間」は**仮の頂点**。辺が増える最短距離は、その辺を通る道だけを直す。
