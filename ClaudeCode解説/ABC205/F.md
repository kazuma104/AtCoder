# ABC205 F - Grid and Tokens

[問題ページ](https://atcoder.jp/contests/abc205/tasks/abc205_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行→駒→列に流す**

## 問題の要約

H×W のマス目に N 個の駒を置きます。駒ごとに置ける長方形の範囲が決まっています。同じ行・同じ列に2個置けません。最大で何個置けますか。

- H, W, N ≤ 100

## 考え方

駒を1つ置くことは、「行を1つ」と「列を1つ」使うことです。行も列も1回しか使えないので、**最大流**の問題になります。

次の順に、水を1ずつ流すと考えます。

```
入口 → 行 → 駒の入口 → 駒の出口 → 列 → 出口
```

- 入口 → 行、列 → 出口：容量1（1回しか使えない）
- 行 → 駒：その行に置けるなら容量1
- 駒の入口 → 出口：容量1（駒は1個）
- 駒 → 列：その列に置けるなら容量1

流せる最大の量が、置ける駒の数です。

流れは最大100なので、「流せる道を1本見つけて、1だけ流す」を繰り返す方法で十分です。使った辺は**逆向き**に変えて、後でやり直せるようにします。

## 小さい例で確認

入力
```text
2 2 3
1 1 1 2
1 1 2 1
2 2 2 2
```

出力
```text
2
```

行も列も2つしかないので、最大2個です。

## コード

```python
H, W, N = map(int, input().split())
S, T = 0, 1
ROW, COL = 2, 2 + H
IN, OUT = 2 + H + W, 2 + H + W + N
graph = [set() for _ in range(OUT + N)]  # 1 流せる行き先

for r in range(H):
    graph[S].add(ROW + r)
for c in range(W):
    graph[COL + c].add(T)
for i in range(N):
    a, b, c, d = map(int, input().split())
    graph[IN + i].add(OUT + i)
    for r in range(a - 1, c):
        graph[ROW + r].add(IN + i)
    for x in range(b - 1, d):
        graph[OUT + i].add(COL + x)

flow = 0
while True:
    # 入口から出口への道を1本探す
    before = {S: -1}
    queue = [S]
    for v in queue:
        for to in graph[v]:
            if to not in before:
                before[to] = v
                queue.append(to)
    if T not in before:
        break
    v = T
    while v != S:  # 通った辺を逆向きにする
        p = before[v]
        graph[p].remove(v)
        graph[v].add(p)
        v = p
    flow += 1
print(flow)
```

計算量：O(流量 × 辺の数)

## 間違えやすいところ

- 駒を1つの頂点にすると、1つの駒を2回使えてしまいます。入口と出口に分けます。

## 覚えておきたいこと

「行と列を1つずつ使う」割り当ては、**行 → 物 → 列**の最大流。
