# ABC295 G - Minimum Reachable City

[問題ページ](https://atcoder.jp/contests/abc295/tasks/abc295_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：もどる矢印で、道をまとめる**

## 問題の要約

頂点 1 を根とする木（親から子への矢印、親の番号の方が小さい）があります。「頂点 u から、その祖先 v への矢印を足す」と「頂点 x から行ける頂点の中の最小の番号を答える」を Q 回行ってください。

- N, Q ≤ 2×10^5

## 考え方

u から祖先 v への矢印を足すと、v から u までの道の頂点は、全部**おたがいに行き来できる**ようになります。だから、1つのグループにまとめてよいです。

番号は、親の方が小さいので、グループの中で一番小さいのは、**一番根に近い頂点**です。x から行けるのは、x のグループの頂点と、その下の頂点だけなので、答えはグループの一番上の頂点です。

### UnionFind でまとめる

グループの代表を、一番上の頂点にします。u と v をまとめるときは、

1. u のグループの一番上の頂点 t を見つける
2. t が v のグループの一番上と違えば、t を親のグループにつなぎ、繰り返す

1回つなぐごとにグループが1つ減るので、つなぐのは全部で N − 1 回までです。

## 小さい例で確認

入力
```text
5
1 2 3 3
5
2 4
1 4 2
2 4
2 5
1 5 1
```

出力
```text
4
2
5
```

4 → 2 を足すと、2, 3, 4 が1つのグループになります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    above = [0, 0] + data[1:N]  # 木での親
    top = list(range(N + 1))

    def find(v):
        while top[v] != v:
            top[v] = top[top[v]]
            v = top[v]
        return v

    out = []
    pos = N + 1
    for _ in range(data[N]):
        if data[pos] == 1:
            u, v = find(data[pos + 1]), find(data[pos + 2])
            while u != v:
                top[u] = above[u]
                u = find(u)
            pos += 3
        else:
            out.append(find(data[pos + 1]))
            pos += 2
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 下の方にある頂点からも上へもどれますが、それは x も同じグループに入っているときだけです。

## 覚えておきたいこと

木に上向きの矢印を足すと、**道が1つのグループ**になる。UnionFind で上へ順につなぐ。
