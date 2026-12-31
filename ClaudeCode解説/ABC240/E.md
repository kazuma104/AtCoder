# ABC240 E - Ranges on Tree

[問題ページ](https://atcoder.jp/contests/abc240/tasks/abc240_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：葉に順に番号を付ける**

## 問題の要約

根付き木の頂点 i に、区間 [L_i, R_i] を割り当てます。部分木が含まれるなら区間も含まれ、部分木が重ならないなら区間も重ならないようにします。使う数の最大値が最小になるものを1つ答えてください。

- N ≤ 2×10^5

## 考え方

**葉**同士は重なってはいけないので、少なくとも葉の個数だけの数が必要です。

逆に、葉の個数だけで作れます。

- 葉に、深さ優先探索の順に 1, 2, 3, … と番号を付ける
- 葉でない頂点の区間は、子の区間を全部含む一番小さい区間（`子の L の最小` 〜 `子の R の最大`）

探索の順に番号を付けるので、同じ部分木の葉は続いた番号になり、違う部分木とは重なりません。

## 小さい例で確認

入力
```text
5
3 4
5 4
1 2
1 4
```

出力
```text
1 3
3 3
2 2
1 2
1 1
```

葉は 5, 3, 2 の順にたどるので、番号 1, 2, 3 が付きます。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

parent = [0] * (N + 1)
L = [N + 1] * (N + 1)
R = [0] * (N + 1)
order = []
stack = [1]
leaves = 0
while stack:  # 深さ優先探索の順に並べる
    v = stack.pop()
    order.append(v)
    children = 0
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            stack.append(to)
            children += 1
    if children == 0:
        leaves += 1
        L[v] = R[v] = leaves

for v in reversed(order):  # 葉から根へ
    p = parent[v]
    L[p] = min(L[p], L[v])
    R[p] = max(R[p], R[v])
for v in range(1, N + 1):
    print(L[v], R[v])
```

計算量：O(N)

## 間違えやすいところ

- 答えは1通りではありません。最大値が葉の個数になっていれば正解です。

## 覚えておきたいこと

木の部分木は、**深さ優先探索の順の番号**を付けると、続いた区間になる。
