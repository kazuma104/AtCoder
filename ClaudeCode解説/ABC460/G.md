# ABC460 G - Vertex Flip Query

[問題ページ](https://atcoder.jp/contests/abc460/tasks/abc460_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重い道に分け、同じ色が続く範囲の合計を取る**

## 問題の要約

N 頂点の木の頂点に、重みと色（0 か 1）があります。「色を逆にする」「重みに x を足す」「頂点 v から、同じ色だけを通って行ける頂点の、重みの合計を答える」を Q 回行ってください。

- N ≤ 3×10^5、Q ≤ 2×10^5

## 考え方

### 重い道に分ける

頂点ごとに、部分木が一番大きい子（**重い子**）をつなげて、木をいくつかの**重い道**に分けます。どの頂点からも、根までに通る重い道は log N 本以下です。重い道の頂点が、続いた場所に並ぶように、番号を付けます。

### 持つ値

頂点 v と色 c について、

```
part[c][v] = （v の重み） + （重い子以外の、色が c の子 u の合計[c][u]）
```

とします。`合計[c][u]` は、u から下へ、色 c だけを通って行ける頂点の重みの合計です。

すると、`合計[c][v]` は、重い道の上で、v から下へ同じ色が続く範囲の part[c] の**区間の和**です。BIT で求まります。

### 変更

頂点 v の「合計[c]」が変わったとき、影響が上へ伝わるのは、重い道の一番上の頂点 t まで、ずっと色 c のときだけです。そのとき、t の親の part[c] が、同じだけ変わります。これを、上の重い道へ続けます。通る道は log N 本以下です。

### 同じ色が続く範囲

「1つ上の頂点と色が違う場所（または重い道の一番上）」に**しるし**を付けておきます。範囲の始まりは「自分以前の最後のしるし」、終わりは「次のしるしの手前」です。しるしを、60 個ずつまとめた整数の木（60 個ごとに1つ上の段）で持つと、とても速く見つかります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 5
1 2 3 4
0 0 1 0
1 2
2 3
2 4
3 1
1 3
3 4
2 3 5
3 3
```

出力
```text
7
10
15
```

最初は 1, 2, 4 がつながっています。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    W = [0] + data[2:2 + N]
    C = [0] + data[2 + N:2 + 2 * N]
    graph = [[] for _ in range(N + 1)]
    p = 2 + 2 * N
    for i in range(p, p + 2 * N - 2, 2):
        graph[data[i]].append(data[i + 1])
        graph[data[i + 1]].append(data[i])
    p += 2 * N - 2
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    size = [1] * (N + 1)
    size[0] = 0
    heavy = [0] * (N + 1)
    for v in reversed(order):
        q = parent[v]
        size[q] += size[v]
        if heavy[q] == 0 or size[v] > size[heavy[q]]:
            heavy[q] = v
    place = [0] * (N + 1)  # 重い道が続いて並ぶ番号（1 から）
    above = [0] * (N + 2)  # 番号ごとの、重い道の一番上の親の番号
    top = [0] * (N + 2)  # 番号ごとの、重い道の一番上の番号
    k = 1
    for v in order:
        if v == 1 or heavy[parent[v]] != v:
            t = k
            a = place[parent[v]]
            while v:
                place[v] = k
                top[k] = t
                above[k] = a
                k += 1
                v = heavy[v]
    color = [0] * (N + 2)
    for v in range(1, N + 1):
        color[place[v]] = C[v]

    # しるしの木
    levels = []
    n = N + 2
    while True:
        n = n // 60 + 1
        levels.append([0] * n)
        if n == 1:
            break

    def flip(i):  # 場所 i のしるしを逆にする
        for level in levels:
            i, r = i // 60, i % 60
            old = level[i]
            level[i] = old ^ (1 << r)
            if old != 0 and level[i] != 0:
                return

    def before(i):  # i 以前の最後のしるし
        i += 1
        for h in range(len(levels)):
            i, r = i // 60, i % 60
            x = levels[h][i] & ((1 << r) - 1)
            if x:
                i = i * 60 + x.bit_length() - 1
                while h:
                    h -= 1
                    i = i * 60 + levels[h][i].bit_length() - 1
                return i

    def after(i):  # i より後の最初のしるし
        for h in range(len(levels)):
            i, r = i // 60, i % 60
            x = levels[h][i] >> r >> 1
            if x:
                i = i * 60 + r + (x & -x).bit_length()
                while h:
                    h -= 1
                    x = levels[h][i]
                    i = i * 60 + (x & -x).bit_length() - 1
                return i

    for i in range(1, N + 1):
        if top[i] == i or color[i] != color[i - 1]:
            flip(i)
    flip(N + 1)

    # part の最初の値と、BIT
    part = [[0] * (N + 1), [0] * (N + 1)]
    total = [0] * (N + 1)  # 頂点ごとの、自分の色での合計
    for v in reversed(order):
        c = C[v]
        i = place[v]
        part[0][i] += W[v]
        part[1][i] += W[v]
        s = part[c][i]
        u = heavy[v]
        if u and C[u] == c:
            s += total[u]
        total[v] = s
        if top[i] == i and v != 1:
            part[c][above[i]] += s
    for bit in part:
        for i in range(1, N + 1):
            j = i + (i & -i)
            if j <= N:
                bit[j] += bit[i]

    def add(c, i, x):
        bit = part[c]
        while i <= N:
            bit[i] += x
            i += i & -i

    def down(c, i):  # 番号 i から下へ、色 c（i の色）が続く範囲の合計
        bit = part[c]
        j = after(i) - 1
        i -= 1
        s = 0
        while j > i:
            s += bit[j]
            j &= j - 1
        while i > j:
            s -= bit[i]
            i &= i - 1
        return s

    def spread(c, i, x):  # 番号 i の合計が x 増えたことを、上へ伝える
        while color[i] == c:
            t = top[i]
            if before(i) != t:
                return
            i = above[t]
            if i == 0:
                return
            add(c, i, x)

    out = []
    for _ in range(Q):
        kind, i = data[p], place[data[p + 1]]
        p += 2
        c = color[i]
        if kind == 1:
            spread(c, i, -down(c, i))
            color[i] = 1 - c
            if top[i] != i:
                flip(i)
            if i < N and top[i + 1] != i + 1:
                flip(i + 1)
            spread(1 - c, i, down(1 - c, i))
        elif kind == 2:
            x = data[p]
            p += 1
            add(0, i, x)
            add(1, i, x)
            spread(c, i, x)
        else:
            while True:  # つながっている一番上へ
                i = before(i)
                if top[i] != i or above[i] == 0 or color[above[i]] != c:
                    break
                i = above[i]
            out.append(down(c, i))
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q log² N)

## 間違えやすいところ

- 色が違う子の分も、親が後で色を変えたときに必要です。だから、part は両方の色について持ちます。

## 覚えておきたいこと

木の「同じ色のつながり」は、**重い道の上の、同じ色が続く区間**に直す。軽い子の分は、親に足しておく。
