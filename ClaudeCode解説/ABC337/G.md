# ABC337 G - Tree Inversion

[問題ページ](https://atcoder.jp/contests/abc337/tasks/abc337_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：部分木の中の個数を、根を動かして足す**

## 問題の要約

木の頂点 u について、`f(u)` = 「u から v への道の上に w があり、v < w」となる組 (v, w) の個数とします。全部の u の f(u) を求めてください。

- N ≤ 2×10^5

## 考え方

### f(1)

根を u にすると、「u から v への道の上に w がある」は、「v が w の部分木の中にある」と同じです。だから、

```
f(u) = Σ_w （根が u のときの、w の部分木の中の、w より小さい番号の個数）
```

です。根が 1 のときは、これを全部の w について計算します。

**PyPy** で提出してください。

### 根を動かす

根を、u から隣の子 v に動かすと、部分木が変わるのは **u と v の2つだけ**です。

- u の部分木：全体 → 「全体から、v 側を除いたもの」
- v の部分木：「v 側」 → 全体

`small(x, w)` = 「根が 1 のときの x の部分木の中の、w より小さい番号の個数」とすると、

- u については、v 側にある u より小さい番号の個数 `small(v, u)` だけ減る
- v については、v 側以外にある v より小さい番号の個数 `(v − 1) − small(v, v)` だけ増える

だから、`f(v) = f(u) − small(v, u) + (v − 1) − small(v, v)` です。

### small の計算

必要なのは、`small(v, v)` と `small(v, 親)` だけです。木をたどった順番に番号を並べると、部分木は連続した範囲になります。

**BIT** に、訪れた頂点の番号を加えながら進めます。部分木に入る前と出た後で、「w より小さい番号の個数」を調べ、その差が small です。

## 小さい例で確認

入力
```text
7
1 2
1 3
2 4
2 5
3 6
3 7
```

出力
```text
0 1 2 4 5 7 8
```

u = 1 では、道の上の w はいつも v 以下なので 0 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    bit = [0] * (N + 1)

    def count(x):  # 今までに訪れた、x より小さい番号の個数
        x -= 1
        s = 0
        while x:
            s += bit[x]
            x &= x - 1
        return s

    parent = [0] * (N + 1)
    own = [0] * (N + 1)  # small(v, v)
    up = [0] * (N + 1)  # small(v, 親)
    order = []
    stack = [1]
    while stack:
        v = stack.pop()
        if v > 0:  # 入る前
            order.append(v)
            p = parent[v]
            own[v] = -count(v)
            if p:
                up[v] = -count(p)
            i = v
            while i <= N:
                bit[i] += 1
                i += i & -i
            stack.append(-v)
            for u in graph[v]:
                if u != p:
                    parent[u] = v
                    stack.append(u)
        else:  # 出た後
            v = -v
            own[v] += count(v)
            if parent[v]:
                up[v] += count(parent[v])
    f = [0] * (N + 1)
    f[1] = sum(own)
    for v in order[1:]:
        f[v] = f[parent[v]] - up[v] + (v - 1) - own[v]
    print(*f[1:])


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 根を動かしたとき、u と v 以外の頂点の部分木は変わりません。

## 覚えておきたいこと

全部の頂点を根にした答えは、**隣に動かしたときの差**を計算する（全方位木 DP）。
