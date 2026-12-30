# ABC306 G - Return to 1

[問題ページ](https://atcoder.jp/contests/abc306/tasks/abc306_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：輪の長さの最大公約数を調べる**

## 問題の要約

有向グラフの頂点 1 から、ちょうど `10^(10^100)` 回移動して頂点 1 にもどってこられるか判定してください（T 個の場合）。

- N, M の合計 ≤ 2×10^5

## 考え方

頂点 1 にもどってくる道の長さを何種類か組み合わせると、十分に大きい数なら、「それらの**最大公約数 g の倍数**」は全部作れます。だから、`10^(10^100)` が g で割り切れるか、つまり g の素因数が **2 と 5 だけ**かを調べればよいです。

### 考える頂点

「1 から行ける」かつ「1 へ行ける」頂点だけを残します。もどってくる道は、この中だけを通ります。

### 最大公約数の求め方

1 からの距離 `d[v]` を幅優先探索で求めます。残した頂点同士の矢印 `u → v` について、

```
d[u] + 1 − d[v]
```

を計算し、全部の最大公約数をとると、それが g です（「1 → u → v」の道と「1 → v」の道の長さの差が、g の倍数でなければならないから）。

輪が1つもなければ g = 0 で、No です。

## 小さい例で確認

入力
```text
2
3 3
1 2
2 3
3 1
2 2
1 2
2 1
```

出力
```text
No
Yes
```

1つ目は g = 3、2つ目は g = 2 です。

## コード

```python
import sys
from math import gcd


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    pos = 1
    out = []
    for _ in range(data[0]):
        N, M = data[pos], data[pos + 1]
        pos += 2
        go = [[] for _ in range(N + 1)]
        back = [[] for _ in range(N + 1)]
        for i in range(pos, pos + 2 * M, 2):
            go[data[i]].append(data[i + 1])
            back[data[i + 1]].append(data[i])
        pos += 2 * M

        def bfs(graph):
            dist = [-1] * (N + 1)
            dist[1] = 0
            queue = [1]
            for v in queue:
                for u in graph[v]:
                    if dist[u] < 0:
                        dist[u] = dist[v] + 1
                        queue.append(u)
            return dist

        d, r = bfs(go), bfs(back)
        g = 0
        for u in range(1, N + 1):
            if d[u] >= 0 and r[u] >= 0:
                for v in go[u]:
                    if r[v] >= 0:
                        g = gcd(g, d[u] + 1 - d[v])
        if g:
            for p in (2, 5):
                while g % p == 0:
                    g //= p
        out.append("Yes" if g == 1 else "No")
    print("\n".join(out))


main()
```

計算量：O(N + M)

## 間違えやすいところ

- 1 へもどれない頂点を含めると、間違った約数になります。

## 覚えておきたいこと

何度でも回れるときに作れる長さは、**輪の長さの最大公約数の倍数**（十分大きければ全部）。
