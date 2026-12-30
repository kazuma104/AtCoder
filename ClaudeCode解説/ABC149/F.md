# ABC149 F - Surrounded Nodes

[問題ページ](https://atcoder.jp/contests/abc149/tasks/abc149_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：期待値を辺に分ける**

## 問題の要約

木の頂点を、それぞれ確率 1/2 で黒く塗ります。黒い頂点を全部含む最小の部分木を S とします。S の中の白い頂点の個数の期待値を、10^9+7 で割った余りの形で求めてください。

- N ≤ 2×10^5

## 考え方

### 白の数を言い換える

`S の白の数 = S の頂点の数 − 黒の数` です。黒の数の期待値は `N/2` です。

### S の頂点の数

S は木なので、空でなければ `頂点の数 = 辺の数 + 1` です。だから、

```
S の頂点の数の期待値 = 辺の数の期待値 + (S が空でない確率)
```

S が空なのは全部白のときだけなので、空でない確率は `1 − (1/2)^N` です。

### 辺の数の期待値

ある辺が S に入るのは、辺の**両側に黒が1個以上**あるときです。片側の頂点が s 個なら、確率は

```
(1 − (1/2)^s) × (1 − (1/2)^(N−s))
```

です。全部の辺について足します。s は、部分木の大きさとして求まります。

## 小さい例で確認

入力
```text
3
1 2
2 3
```

出力
```text
125000001
```

白い2番を1番と3番の黒が挟む確率は 1/8 です。1/8 を 10^9+7 の世界で表した数です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

parent = [0] * (N + 1)
order = [1]
for v in order:  # 根から順に並べる
    for u in graph[v]:
        if u != parent[v]:
            parent[u] = v
            order.append(u)

size = [1] * (N + 1)
for v in reversed(order):
    size[parent[v]] += size[v]

MOD = 10**9 + 7
HALF = (MOD + 1) // 2  # 1/2
power = [1] * (N + 1)  # (1/2) の累乗
for i in range(N):
    power[i + 1] = power[i] * HALF % MOD

ans = 1 - power[N]  # S が空でない確率
for v in range(2, N + 1):
    s = size[v]
    ans += (1 - power[s]) * (1 - power[N - s])
ans -= N * HALF
print(ans % MOD)
```

計算量：O(N)

## 間違えやすいところ

- S が空のときだけ、`頂点の数 = 辺の数 + 1` が成り立ちません。

## 覚えておきたいこと

期待値は足し算に分けられる。木なら**辺ごとの確率**を足す。
