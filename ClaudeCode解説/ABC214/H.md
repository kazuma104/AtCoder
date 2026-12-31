# ABC214 H - Collecting

[問題ページ](https://atcoder.jp/contests/abc214/tasks/abc214_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：まとめてから費用を流す**

## 問題の要約

有向グラフの頂点に落とし物があります。K 人が、それぞれ頂点 1 から出発して好きに移動し、訪れた頂点の物を全部拾います。拾える最大の個数を求めてください。

- N, M ≤ 2×10^5、K ≤ 10

## 考え方

### 1. 行き来できる頂点をまとめる

お互いに行き来できる頂点（**強連結成分**）は、1人が全部まわれるので、1つの頂点にまとめます。すると、輪のないグラフになり、左から右に並べられます（トポロジカル順）。

### 2. K 人の道を選ぶ

「K 本の道で、通った頂点の個数の合計を最大に」という問題です。同じ頂点の物は1回しか拾えません。これは**最小費用流**で解けます。

頂点を「入口」と「出口」に分け、入口から出口へ2本の道を作ります。

- 拾う道：1人だけ通れる
- 拾わない道：何人でも通れる

### 3. 「拾い損ねた数」を費用にする

費用がマイナスだと計算しにくいので、トポロジカル順に並べた頂点の個数の合計を使って、「**飛ばした頂点の物の数**」を費用にします。

- 拾う道：0
- 拾わない道：X（その頂点の数）
- u の出口 → v の入口：u と v の間に並んでいる頂点の個数の合計
- u の出口 → 終わり：u より後ろの頂点の合計

1人分の道の費用は「全体 − 拾った数」になり、全部 0 以上なので、**ダイクストラ法**が使えます。1人ずつ、K 回流します（2回目からは、「ポテンシャル」で費用を 0 以上に直す）。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 2 1
1 2
1 3
5 2 3
```

出力
```text
8
```

1人なので、1 → 3 で 5+3 = 8 です。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    graph = [[] for _ in range(N)]
    back = [[] for _ in range(N)]
    for i in range(M):
        a, b = data[3 + 2 * i] - 1, data[4 + 2 * i] - 1
        graph[a].append(b)
        back[b].append(a)
    X = data[3 + 2 * M:]

    # 頂点 1 から行ける頂点を、終わった順に並べる
    seen = [False] * N
    seen[0] = True
    finish = []
    used = [0] * N
    stack = [0]
    while stack:
        v = stack[-1]
        if used[v] < len(graph[v]):
            to = graph[v][used[v]]
            used[v] += 1
            if not seen[to]:
                seen[to] = True
                stack.append(to)
        else:
            finish.append(v)
            stack.pop()

    # 逆向きにたどって、強連結成分にまとめる（番号はトポロジカル順）
    group = [-1] * N
    weight = []
    for root in reversed(finish):
        if group[root] >= 0:
            continue
        g = len(weight)
        group[root] = g
        total = 0
        stack = [root]
        while stack:
            v = stack.pop()
            total += X[v]
            for to in back[v]:
                if seen[to] and group[to] < 0:
                    group[to] = g
                    stack.append(to)
        weight.append(total)
    G = len(weight)
    before = [0] * (G + 1)  # 前にある成分の合計
    for i in range(G):
        before[i + 1] = before[i] + weight[i]

    # 辺 e の逆向きは e ^ 1
    GOAL = 2 * G
    edges = [[] for _ in range(2 * G + 1)]
    to, cap, cost = [], [], []

    def add(a, b, c, d):
        edges[a].append(len(to))
        to.append(b)
        cap.append(c)
        cost.append(d)
        edges[b].append(len(to))
        to.append(a)
        cap.append(0)
        cost.append(-d)

    for g in range(G):  # 入口 2g、出口 2g+1
        add(2 * g, 2 * g + 1, 1, 0)
        add(2 * g, 2 * g + 1, K, weight[g])
        add(2 * g + 1, GOAL, K, before[G] - before[g + 1])
    for v in finish:
        g = group[v]
        for u in graph[v]:
            h = group[u]
            if g != h:
                add(2 * g + 1, 2 * h, K, before[h] - before[g + 1])

    INF = 10**18
    potential = [0] * (2 * G + 1)
    ans = 0
    for _ in range(K):
        dist = [INF] * (2 * G + 1)
        by = [-1] * (2 * G + 1)
        dist[0] = 0
        heap = [(0, 0)]
        while heap:
            d, v = heappop(heap)
            if d > dist[v]:
                continue
            if v == GOAL:
                break
            base = d + potential[v]
            for e in edges[v]:
                if cap[e]:
                    u = to[e]
                    new = base + cost[e] - potential[u]
                    if new < dist[u]:
                        dist[u] = new
                        by[u] = e
                        heappush(heap, (new, u))
        far = dist[GOAL]
        for v in range(2 * G + 1):
            potential[v] += min(dist[v], far)
        gain = before[G] - potential[GOAL]  # この人が拾う数
        if gain == 0:
            break
        ans += gain
        v = GOAL
        while v != 0:
            e = by[v]
            cap[e] -= 1
            cap[e ^ 1] += 1
            v = to[e ^ 1]
    print(ans)


main()
```

計算量：O(K(N + M) log N)

## 間違えやすいところ

- 1人ずつ「一番多く拾える道」を選ぶだけでは、最善にならないことがあります。最小費用流では、前の人の道を途中で変えられます。

## 覚えておきたいこと

「K 本の道で合計を最大に」は**最小費用流**。輪があれば、先に強連結成分にまとめる。
