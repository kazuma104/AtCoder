# ABC304 E - Good Graph

[問題ページ](https://atcoder.jp/contests/abc304/tasks/abc304_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つながってはいけない組を、集合で覚える**

## 問題の要約

N 頂点 M 辺のグラフと、「つながってはいけない2頂点の組」が K 個あります（今は全部守られている）。「辺 (p, q) を1本足しても守られるか」という質問に Q 個答えてください（それぞれ独立）。

- N, M, K, Q ≤ 2×10^5

## 考え方

辺 (p, q) を足すと、p のかたまりと q のかたまりが1つになります。それで困るのは、「p のかたまりの頂点と、q のかたまりの頂点」が、つながってはいけない組にあるときです。

1. **UnionFind** で、最初のグラフのかたまりを求める
2. つながってはいけない組 (x, y) を、**代表の組**に直して集合に入れる
3. 質問 (p, q) の代表の組が、集合にあれば No、なければ Yes

(x, y) と (y, x) は同じなので、小さい方を先に書くようにそろえます。

## 小さい例で確認

入力
```text
6 6
1 2
2 3
2 3
3 1
5 4
5 5
3
1 5
2 6
4 3
4
2 5
2 6
5 6
5 4
```

出力
```text
No
No
Yes
Yes
```

かたまりは {1,2,3}, {4,5}, {6} です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    pos = 2
    for _ in range(M):
        parent[find(data[pos])] = find(data[pos + 1])
        pos += 2
    bad = set()
    for _ in range(data[pos]):
        x, y = find(data[pos + 1]), find(data[pos + 2])
        bad.add((x, y) if x < y else (y, x))
        pos += 2
    pos += 1
    out = []
    for _ in range(data[pos]):
        p, q = find(data[pos + 1]), find(data[pos + 2])
        out.append("No" if ((p, q) if p < q else (q, p)) in bad else "Yes")
        pos += 2
    print("\n".join(out))


main()
```

計算量：O((N + M + K + Q) log N)

## 間違えやすいところ

- 質問は独立なので、実際に辺を足してはいけません。

## 覚えておきたいこと

かたまり同士の関係は、**代表の組**に直して集合で調べる。
