# ABC319 G - Counting Shortest Paths

[問題ページ](https://atcoder.jp/contests/abc319/tasks/abc319_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：引き算で、消されていない辺を数える**

## 問題の要約

N 頂点の完全グラフから、M 本の辺を消しました。頂点 1 から N への最短の道は何通りありますか（998244353 で割った余り。なければ −1）。

- N, M ≤ 2×10^5

## 考え方

残っている辺はとても多いので、**消した辺**の方を使います。

### 距離

まだ訪れていない頂点の集合を持ちます。頂点 v から、その集合の頂点のうち「v との辺が消されていない」ものへ全部進み、集合から取り除きます。残るのは、消された辺でつながっているものだけなので、全体で `O(N + M)` です。

### 道の数

距離 d の頂点 v への道の数は、距離 d − 1 の頂点 u のうち、辺 (u, v) があるものの道の数の合計です。

```
ways[v] = （距離 d−1 の頂点の ways の合計） − （そのうち、v との辺が消されたものの ways の合計）
```

と計算すれば、これも消した辺だけを見れば済みます。

## 小さい例で確認

入力
```text
6 4
2 3
3 5
1 6
2 6
```

出力
```text
3
```

1 → 3, 4, 5 → 6 の3通りです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    MOD = 998244353
    cut = [set() for _ in range(N + 1)]
    for i in range(2, 2 + 2 * M, 2):
        u, v = data[i], data[i + 1]
        cut[u].add(v)
        cut[v].add(u)
    dist = [-1] * (N + 1)
    dist[1] = 0
    rest = list(range(2, N + 1))
    queue = [1]
    for v in queue:
        remain = []
        for u in rest:
            if u in cut[v]:
                remain.append(u)
            else:
                dist[u] = dist[v] + 1
                queue.append(u)
        rest = remain
        if not rest:
            break
    if dist[N] < 0:
        print(-1)
        return
    ways = [0] * (N + 1)
    ways[1] = 1
    total = [0] * (N + 1)  # 距離ごとの ways の合計
    total[0] = 1
    for v in queue[1:]:
        d = dist[v]
        x = total[d - 1]
        for u in cut[v]:
            if dist[u] == d - 1:
                x -= ways[u]
        ways[v] = x % MOD
        total[d] = (total[d] + ways[v]) % MOD
    print(ways[N])


main()
```

計算量：O(N + M)

## 間違えやすいところ

- 完全グラフの辺を全部作ると、200億本になります。

## 覚えておきたいこと

辺が多すぎるグラフは、**ない辺の方**を持って、全体から引く。
