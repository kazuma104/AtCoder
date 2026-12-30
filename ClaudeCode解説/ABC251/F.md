# ABC251 F - Two Spanning Trees

[問題ページ](https://atcoder.jp/contests/abc251/tasks/abc251_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：深さ優先探索の木と幅優先探索の木**

## 問題の要約

つながったグラフから、2つの全域木を作ってください（根は頂点 1）。T1 は、使わなかった辺の両端が必ず「祖先と子孫」の関係になる木、T2 は、使わなかった辺の両端が決して「祖先と子孫」にならない木です。

- N, M ≤ 2×10^5

## 考え方

### T1 は深さ優先探索（DFS）の木

DFS では、頂点 u にいる間に、つながっている頂点を全部調べ終わるまでもどりません。だから、使わなかった辺 (u, v) の片方は、必ずもう片方の下にあります。

### T2 は幅優先探索（BFS）の木

BFS では、辺でつながった2頂点の深さの差は 1 以下です。使わなかった辺の両端が祖先と子孫なら、深さの差が 1 で、親子になります。でも親子を結ぶ辺は木に使っているので、ありえません。

DFS は、再帰を使わず、スタックで書きます。「次に調べる隣の頂点」を覚えながら進みます。

## 小さい例で確認

入力
```text
3 3
1 2
2 3
1 3
```

出力
```text
1 3
3 2
1 2
1 3
```

DFS の木はまっすぐ、BFS の木は 1 から2本出ます（答えは一例）。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
out = []

# BFS の木（後で出力する）
seen = [False] * (N + 1)
seen[1] = True
queue = [1]
bfs = []
for v in queue:
    for to in graph[v]:
        if not seen[to]:
            seen[to] = True
            bfs.append(f"{v} {to}")
            queue.append(to)

# DFS の木
seen = [False] * (N + 1)
seen[1] = True
stack = [1]
while stack:
    v = stack[-1]
    if graph[v]:
        to = graph[v].pop()  # 次に調べる隣の頂点
        if not seen[to]:
            seen[to] = True
            out.append(f"{v} {to}")
            stack.append(to)
    else:
        stack.pop()
print("\n".join(out + bfs))
```

計算量：O(N + M)

## 間違えやすいところ

- 「隣の頂点を全部スタックに入れて印を付ける」書き方だと、DFS の木になりません。

## 覚えておきたいこと

使わなかった辺は、**DFS の木では上下の関係、BFS の木では上下でない関係**。
