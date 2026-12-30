# ABC294 G - Distance Queries on a Tree

[問題ページ](https://atcoder.jp/contests/abc294/tasks/abc294_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辺の重みを、部分木全体に効かせる**

## 問題の要約

重み付きの木に対して、「辺 i の重みを w に変える」「頂点 u と v の距離を答える」を Q 回行ってください。

- N, Q ≤ 2×10^5

## 考え方

根からの距離を `depth[v]` とすると、

```
u と v の距離 = depth[u] + depth[v] − 2 × depth[u と v の最小共通祖先]
```

です。

### 辺の変更

辺の重みが d 増えると、その辺の**下の部分木**の全部の頂点の depth が d 増えます。

頂点に「深さ優先で訪れた順」の番号を付けると、部分木は**続いた番号の区間**になります。だから、「区間に d を足す」「1点の値を見る」ができる BIT を使えば、どちらも O(log N) です。

### 最小共通祖先

一番大きい子を「重い子」とし、重い子だけをたどる道の一番上を `head[v]` とします（HL 分解）。u と v の head が同じになるまで、head の深い方を上へ動かしていくと、多くても `log N` 回で見つかります。

## 小さい例で確認

入力
```text
3
1 2 5
1 3 7
3
2 2 3
1 1 1
2 2 3
```

出力
```text
12
8
```

5 + 7 が、1 + 7 に変わります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    weight = [0] * N
    pos = 1
    ends = [None]
    for i in range(1, N):
        u, v, w = data[pos:pos + 3]
        pos += 3
        graph[u].append(v)
        graph[v].append(u)
        weight[i] = w
        ends.append((u, v))
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    size = [1] * (N + 1)
    for v in reversed(order):
        size[parent[v]] += size[v]
    # 重い子を先に訪れる順番の番号を付ける
    head = [0] * (N + 1)
    number = [0] * (N + 1)
    head[1] = 1
    number[1] = 1
    for v in order:
        heavy = 0
        for u in graph[v]:
            if u != parent[v] and (heavy == 0 or size[u] > size[heavy]):
                heavy = u
        now = number[v] + 1
        if heavy:
            head[heavy] = head[v]
            number[heavy] = now
            now += size[heavy]
        for u in graph[v]:
            if u != parent[v] and u != heavy:
                head[u] = u
                number[u] = now
                now += size[u]

    tree = [0] * (N + 2)

    def add(i, d):
        while i <= N:
            tree[i] += d
            i += i & -i

    def depth(v):
        i = number[v]
        s = 0
        while i:
            s += tree[i]
            i &= i - 1
        return s

    child = [0] * N  # 辺の下側の頂点
    for i in range(1, N):
        u, v = ends[i]
        c = v if parent[v] == u else u
        child[i] = c
        add(number[c], weight[i])
        add(number[c] + size[c], -weight[i])

    out = []
    Q = data[pos]
    pos += 1
    for _ in range(Q):
        t, a, b = data[pos:pos + 3]
        pos += 3
        if t == 1:
            d = b - weight[a]
            weight[a] = b
            c = child[a]
            add(number[c], d)
            add(number[c] + size[c], -d)
        else:
            u, v = a, b
            while head[u] != head[v]:
                # 番号の大きい方の head は、もう片方の祖先ではない
                if number[u] > number[v]:
                    u = parent[head[u]]
                else:
                    v = parent[head[v]]
            top = u if number[u] < number[v] else v
            out.append(depth(a) + depth(b) - 2 * depth(top))
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 与えられる辺は、どちらの端が親か分かりません。先に調べておきます。

## 覚えておきたいこと

木の部分木は、**訪れた順の番号で区間**になる。木の問題を列の問題に直せる。
