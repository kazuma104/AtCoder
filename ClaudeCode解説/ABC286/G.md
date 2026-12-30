# ABC286 G - Unique Walk

[問題ページ](https://atcoder.jp/contests/abc286/tasks/abc286_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：何度でも通れる辺は、つぶしてしまう**

## 問題の要約

つながったグラフで、決められた辺の集合 S の辺をちょうど1回ずつ通り、ほかの辺は何回通ってもよい（通らなくてもよい）歩き方があるか判定してください。

- N, M ≤ 2×10^5

## 考え方

S に入っていない辺は何回でも通れるので、その辺でつながった頂点の間は、自由に行き来できます。だから、**1つの頂点にまとめて**よいです（UnionFind を使う）。

まとめた後のグラフには、S の辺だけが残ります。「全部の辺をちょうど1回ずつ通る」のは、**一筆書き**です。

一筆書きができる条件は、

- グラフがつながっている（元のグラフがつながっているので、必ず満たされる）
- 辺が奇数本の頂点の個数が、**0 個か 2 個**

です。

## 小さい例で確認

入力
```text
4 3
1 2
1 3
1 4
3
1 2 3
```

出力
```text
No
```

辺が奇数本の頂点が4つあります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    U = data[2:2 + 2 * M:2]
    V = data[3:3 + 2 * M:2]
    once = [False] * M
    for x in data[3 + 2 * M:]:
        once[x - 1] = True
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for u, v, o in zip(U, V, once):
        if not o:
            parent[find(u)] = find(v)
    odd = [0] * (N + 1)  # 辺の本数の偶奇
    for u, v, o in zip(U, V, once):
        if o:
            odd[find(u)] ^= 1
            odd[find(v)] ^= 1
    print("Yes" if sum(odd) in (0, 2) else "No")


main()
```

計算量：O((N + M) log N)

## 間違えやすいところ

- まとめた後、両端が同じ頂点になる辺は、その頂点の本数を2増やします。偶奇は変わりません。

## 覚えておきたいこと

「何回でも通れる辺」は頂点をまとめる。「ちょうど1回ずつ」は**一筆書きの条件**。
