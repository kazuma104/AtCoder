# ABC293 D - Tying Rope

[問題ページ](https://atcoder.jp/contests/abc293/tasks/abc293_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：輪なら、ロープの数と結び目の数が同じ**

## 問題の要約

両端が赤と青の N 本のロープを、M 回結びます（1つの端は1回まで）。ひとつながりのかたまりのうち、輪になっているものと、なっていないものの個数を答えてください。

- N, M ≤ 2×10^5

## 考え方

ロープを頂点、結び目を辺と考えます。1本のロープの端は2つなので、どの頂点の辺も2本までです。

すると、つながったかたまりは、「**一本道**」か「**輪**」のどちらかです。

- 一本道：辺の数 = 頂点の数 − 1
- 輪：辺の数 = 頂点の数

UnionFind で辺を足していくとき、**すでにつながっている2つを結んだら、輪が1つできた**ことになります（自分の両端を結んだときも）。

輪でないものの個数は、`全部のかたまりの数 − 輪の数` です。

## 小さい例で確認

入力
```text
5 3
3 R 5 B
5 R 3 B
4 R 2 B
```

出力
```text
1 2
```

{3, 5} が輪、{2, 4} と {1} が輪でないものです。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


rings = 0
groups = N
for _ in range(M):
    a, _, c, _ = input().split()
    a, c = find(int(a)), find(int(c))
    if a == c:
        rings += 1
    else:
        parent[a] = c
        groups -= 1
print(rings, groups - rings)
```

計算量：O(N + M log N)

## 間違えやすいところ

- どの色の端を結んだかは、答えに関係ありません。

## 覚えておきたいこと

辺が2本以下のグラフは、**一本道か輪**だけ。輪は「つながっているものを結んだとき」にできる。
