# ABC259 F - Select Edges

[問題ページ](https://atcoder.jp/contests/abc259/tasks/abc259_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：子への辺を、得な順に選ぶ**

## 問題の要約

木の辺をいくつか選びます。頂点 i につながる辺は d_i 本まで選べます。選んだ辺の重みの合計の最大値を求めてください。

- N ≤ 3×10^5

## 考え方

木の DP をします。頂点 v の部分木について、

- `free[v]` = 親への辺を**使わない**ときの最大（子への辺は d_v 本まで）
- `used[v]` = 親への辺を**使う**ときの最大（子への辺は d_v − 1 本まで。親への辺の重みはまだ足さない）

子 c への辺を使わないなら `free[c]`、使うなら `used[c] + w` です。まず全部使わないことにして `free[c]` を足し、使うことで増える分

```
gain = used[c] + w − free[c]
```

の**大きい順に**、プラスのものだけを d 本まで足します。

d_v = 0 の頂点は、親への辺を使えないので、`used` はとても小さい値にします。

## 小さい例で確認

入力
```text
4
1 2 1 1
1 2 5
2 3 4
2 4 3
```

出力
```text
9
```

頂点2は2本までなので 5 + 4 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    d = data[1:1 + N]
    graph = [[] for _ in range(N)]
    for i in range(1 + N, len(data), 3):
        u, v, w = data[i] - 1, data[i + 1] - 1, data[i + 2]
        graph[u].append((v, w))
        graph[v].append((u, w))

    parent = [-1] * N
    parent_w = [0] * N
    order = [0]
    for v in order:
        for c, w in graph[v]:
            if c != parent[v]:
                parent[c] = v
                parent_w[c] = w
                order.append(c)

    INF = 10**18
    base = [0] * N  # 子の free の合計
    gains = [[] for _ in range(N)]
    for v in reversed(order):
        good = sorted(gains[v], reverse=True)
        free = base[v] + sum(good[:d[v]])
        used = base[v] + sum(good[:d[v] - 1]) if d[v] > 0 else -INF
        p = parent[v]
        if p < 0:
            print(free)
            return
        base[p] += free
        gain = used + parent_w[v] - free
        if gain > 0:
            gains[p].append(gain)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 重みがマイナスの辺もあります。得にならない辺は選びません。

## 覚えておきたいこと

「d 本まで選べる」木の DP は、**増える分を大きい順に**選ぶ。
