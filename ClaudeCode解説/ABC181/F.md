# ABC181 F - Silver Woods

[問題ページ](https://atcoder.jp/contests/abc181/tasks/abc181_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：すき間の狭い順につなぐ**

## 問題の要約

横に長い通路（上下の壁は y = ±100）に、N 本の釘があります。左から右へ通れる円の、最大の半径を求めてください。

- N ≤ 100

## 考え方

### 円が通れない条件

2本の釘の間を円が通れるのは、`間の距離 ≥ 直径` のときです。

直径より近い釘や壁を線でつないでいくと、**上の壁から下の壁までつながったとき**、円はそこを通り抜けられません。

### 解き方

釘と、上の壁、下の壁を頂点とします。間の距離を辺の長さとして、**短い辺から順に**つないでいきます（Union-Find）。

上の壁と下の壁が初めてつながったときの辺の長さが、通れる最大の直径です。半径はその半分です。

## 小さい例で確認

入力
```text
1
0 0
```

出力
```text
50.0
```

釘と壁の間は 100 なので、半径は 50 です。

## コード

```python
from math import hypot

N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
TOP, BOTTOM = N, N + 1

edges = [(200, TOP, BOTTOM)]
for i, (x, y) in enumerate(P):
    edges.append((100 - y, i, TOP))
    edges.append((y + 100, i, BOTTOM))
    for j in range(i):
        edges.append((hypot(x - P[j][0], y - P[j][1]), i, j))
edges.sort()

parent = list(range(N + 2))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


for length, a, b in edges:
    parent[find(a)] = find(b)
    if find(TOP) == find(BOTTOM):
        print(length / 2)
        break
```

計算量：O(N² log N)

## 間違えやすいところ

- 円の動きを直接シミュレーションする必要はありません。

## 覚えておきたいこと

「通り抜けられるか」は、**反対側の壁同士がつながるか**で考える。
