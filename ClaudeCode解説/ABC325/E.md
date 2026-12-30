# ABC325 E - Our clients, please wait a moment

[問題ページ](https://atcoder.jp/contests/abc325/tasks/abc325_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：車の最短と、電車の最短を足す**

## 問題の要約

N 個の都市の間を、車（`D × A` 分）か電車（`D × B + C` 分）で移動します。車から電車へは乗りかえられますが、電車から車へは乗りかえられません。都市 1 から N への最短の時間を求めてください。

- N ≤ 1000

## 考え方

乗りかえは「車 → 電車」だけなので、移動は「都市 1 から都市 k まで車、k から N まで電車」という形になります（k = 1 や k = N なら、片方だけ）。

だから、

- 都市 1 から、車だけで行く最短時間
- 都市 N から、電車だけで行く最短時間（距離はどちら向きも同じ）

をそれぞれ**ダイクストラ法**で求め、全部の k についての和の最小が答えです。

辺が `N²` 本あるので、ヒープを使わず、「まだ決まっていない中の最小を探す」ことを N 回行う方法が速いです。numpy を使えば、1回の計算が配列の計算だけで済みます。

## 小さい例で確認

入力
```text
4 8 5 13
0 6 2 15
6 0 3 5
2 3 0 13
15 5 13 0
```

出力
```text
78
```

1 → 3 → 2 を車で 16 + 24、2 → 4 を電車で 25 + 13 です。

## コード

```python
import sys
import numpy as np


def dijkstra(cost, start):
    n = len(cost)
    INF = 10**18
    dist = np.full(n, INF, dtype=np.int64)
    dist[start] = 0
    waiting = dist.copy()  # 決まった都市は INF にする
    for _ in range(n):
        v = int(waiting.argmin())
        better = dist[v] + cost[v]
        mask = better < dist
        dist[mask] = better[mask]
        waiting[mask] = better[mask]
        waiting[v] = INF
    return dist


data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, A, B, C = data[:4].tolist()
D = data[4:].reshape(N, N)
car = dijkstra(D * A, 0)
train = dijkstra(D * B + C, N - 1)
print((car + train).min())
```

計算量：O(N²)

## 間違えやすいところ

- 電車は、1回乗るたびに C 分かかります。

## 覚えておきたいこと

「途中で1回だけ切りかえる」最短は、**前半と後半を両端から求めて足す**。
