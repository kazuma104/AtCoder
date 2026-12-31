# ABC163 F - path pass i

[問題ページ](https://atcoder.jp/contests/abc163/tasks/abc163_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：その色を消したときのかたまり**

## 問題の要約

頂点に色の付いた木があります。それぞれの色 k について、色 k の頂点を1つ以上通る道（1点だけの道も含む）の数を求めてください。

- N ≤ 2×10^5

## 考え方

### 反対を数える

色 k を**1つも通らない**道を数えて、全体 `N(N+1)÷2` から引きます。

色 k の頂点を全部取り除くと、木はいくつかのかたまりに分かれます。大きさ s のかたまりの中の道は `s(s+1)÷2` 本です。

### かたまりの大きさ

頂点 1 を根とします。かたまりは「色 k の頂点 v の、ある子 u の下」か「根のかたまり」です。大きさは、

```
(u の部分木の大きさ) − (その中で、最初に出会う色 k の頂点たちの部分木の大きさ)
```

### 1回の深さ優先探索で求める

探索の途中で、色ごとに「今いるかたまり」の番号を持っておきます。

- 色 c の頂点 v に着いたら、今いる c のかたまりから `size[v]` を引く
- v から子 u に進むときは、色 c の今のかたまりを「u のかたまり」に変え、戻るときに元に戻す

## 小さい例で確認

入力
```text
3
1 2 1
1 2
2 3
```

出力
```text
5
4
0
```

色1を消すと頂点2だけなので 6−1 = 5。色2を消すと1点が2つで 6−2 = 4 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
C = [0] + list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

parent = [0] * (N + 1)
order = [1]
for v in order:
    for u in graph[v]:
        if u != parent[v]:
            parent[u] = v
            order.append(u)
size = [1] * (N + 1)
for v in reversed(order):
    size[parent[v]] += size[v]

# かたまりの大きさ。1〜N は「頂点 u の下」、N+c は「色 c の、根のかたまり」
rest = size[:N + 1] + [N] * N
now = [N + c for c in range(N + 1)]  # 色ごとの、今いるかたまり

stack = [(1, -1)]  # (頂点, 戻す値)。戻す値が 0 以上なら、戻るとき
while stack:
    v, old = stack.pop()
    c = C[parent[v]]  # 親の色
    if old >= 0:
        now[c] = old  # 元に戻す
        continue
    if v != 1:
        stack.append((v, now[c]))
        now[c] = v
    rest[now[C[v]]] -= size[v]
    for u in graph[v]:
        if u != parent[v]:
            stack.append((u, -1))

ans = [N * (N + 1) // 2] * (N + 1)
for v in range(2, N + 1):
    s = rest[v]
    ans[C[parent[v]]] -= s * (s + 1) // 2
for c in range(1, N + 1):
    s = rest[N + c]
    ans[c] -= s * (s + 1) // 2
print("\n".join(map(str, ans[1:])))
```

計算量：O(N)

## 間違えやすいところ

- 1点だけの道も数えます。だから `s(s−1)÷2` ではなく `s(s+1)÷2` です。

## 覚えておきたいこと

「1つ以上通る」は、**1つも通らないものを引く**。
