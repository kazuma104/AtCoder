# ABC460 F - Farthest Pair Query

[問題ページ](https://atcoder.jp/contests/abc460/tasks/abc460_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：直径のはしを、セグメント木で合わせる**

## 問題の要約

木の頂点は、最初は全部黒です。「頂点 x の色を逆にして、黒い頂点同士の距離の最大を答える」を Q 回行ってください。

- N, Q ≤ 10^5

## 考え方

### 直径の性質

頂点の集まり P の中で一番遠い2頂点を (a, b)、集まり Q では (c, d) とします。このとき、P と Q を合わせた集まりで一番遠い2頂点は、**a, b, c, d の中の2つ**です。

だから、頂点の番号を区間に分けた**セグメント木**に、「区間の中の黒い頂点で、一番遠い2頂点とその距離」を持てば、2つの区間を合わせるときに、6 通り（うち2つは計算済み）を調べるだけで済みます。1回の色の変更で、直す区間は 17 個です。

### 距離を O(1) で

距離は `深さ[u] + 深さ[v] − 2 × 深さ[一番近い共通の先祖]` です。頂点を深さ優先探索の順に並べ、「その場所の頂点の**親の深さ**」の列を作ると、共通の先祖の深さは、2つの頂点の間（左の頂点は除く）の最小になります。

区間の最小は、長さが 2 の累乗の区間の最小を全部作っておけば（スパーステーブル）、2つを見るだけで求まります。

最初から頂点を深さ優先探索の順の番号に付けかえておくと、簡単です。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4
1 2
2 3
3 4
3
4
1
4
```

出力
```text
2
1
2
```

1 回目の後は 1, 2, 3 が黒なので 2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        graph[data[i]].append(data[i + 1])
        graph[data[i + 1]].append(data[i])
    number = [-1] * (N + 1)  # 深さ優先探索の順の番号
    depth = [0] * N
    upper = [0] * N  # 親の深さ
    stack = [(1, 0)]
    k = 0
    while stack:
        v, d = stack.pop()
        number[v] = k
        depth[k] = d
        upper[k] = d - 1
        k += 1
        for u in graph[v]:
            if number[u] < 0:
                stack.append((u, d + 1))
    table = [upper]
    j = 1
    while 2 * j <= N:
        t = table[-1]
        table.append([x if x < y else y for x, y in zip(t, t[j:])])
        j *= 2

    def distance(u, v):
        if u == v:
            return 0
        if u > v:
            u, v = v, u
        h = (v - u).bit_length() - 1
        t = table[h]
        x, y = t[u + 1], t[v + 1 - (1 << h)]
        return depth[u] + depth[v] - 2 * (x if x < y else y)

    size = 1 << (N - 1).bit_length()
    first = [-1] * (2 * size)  # 一番遠い 2 頂点（黒がなければ -1）
    second = [-1] * (2 * size)
    length = [0] * (2 * size)

    def merge(v):
        l, r = 2 * v, 2 * v + 1
        if first[l] < 0:
            l, r = r, l
        a, b, best = first[l], second[l], length[l]
        if first[r] >= 0:
            c, d = first[r], second[r]
            p, q = a, b
            if length[r] > best:
                p, q, best = c, d, length[r]
            for x in (a, b):
                for y in (c, d):
                    z = distance(x, y)
                    if z > best:
                        p, q, best = x, y, z
            a, b = p, q
        first[v], second[v], length[v] = a, b, best

    for v in range(N):
        first[size + v] = second[size + v] = v
    for v in range(size - 1, 0, -1):
        merge(v)
    out = []
    for x in data[2 * N:]:
        v = number[x] + size
        first[v] = second[v] = -1 if first[v] >= 0 else v - size
        v >>= 1
        while v:
            merge(v)
            v >>= 1
        out.append(length[1])
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 黒い頂点が1つだけの区間では、2つのはしが同じ頂点になります。

## 覚えておきたいこと

木の「一番遠い2点」は、**2つの集まりのはし 4 点だけで合わせられる**。セグメント木に乗せられる。
