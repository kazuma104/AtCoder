# ABC434 E - Distribute Bunnies

[問題ページ](https://atcoder.jp/contests/abc434/tasks/abc434_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ウサギを辺、座標を頂点と考える**

## 問題の要約

N 匹のウサギがいて、ウサギ i は `X_i − R_i` か `X_i + R_i` へ跳びます。跳んだ後にウサギがいる座標の種類数の最大を求めてください。

- N ≤ 2×10^5

## 考え方

座標を**頂点**、ウサギを `X_i − R_i` と `X_i + R_i` を結ぶ**辺**と考えます。ウサギは、自分の辺の両はしのどちらかを選びます。

つながった部分（連結成分）ごとに考えると、

- 頂点の数より多くは選べない。辺の数より多くも選べない
- 木（辺 = 頂点 − 1）なら、1つの頂点を根にして、どの辺も根から遠い方を選べば、辺の数だけ選べる
- 輪があるなら、輪の頂点も全部選べるので、頂点の数だけ選べる

だから、答えは、連結成分ごとの `min(頂点の数, 辺の数)` の合計です。**Union-Find** で求めます。

## 小さい例で確認

入力
```text
4
3 1
3 1
3 1
10 2
```

出力
```text
3
```

座標 2 と 4 の成分は 2、8 と 12 の成分は 1 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    number = {}  # 座標 -> 頂点の番号
    parent = []
    edges = []

    def get(x):
        if x not in number:
            number[x] = len(parent)
            parent.append(len(parent))
        return number[x]

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for x, r in zip(data[1::2], data[2::2]):
        a, b = get(x - r), get(x + r)
        edges.append(a)
        parent[find(a)] = find(b)
    n = len(parent)
    vertex, edge = [0] * n, [0] * n
    for v in range(n):
        vertex[find(v)] += 1
    for a in edges:
        edge[find(a)] += 1
    print(sum(min(v, e) for v, e in zip(vertex, edge)))


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ場所を結ぶ辺が何本あっても、選べるのは頂点の数までです。

## 覚えておきたいこと

「2つのうちどちらかを選ぶ」は、**辺がどちらかの頂点を選ぶ**グラフ。答えは `min(頂点, 辺)`。
