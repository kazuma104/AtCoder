# ABC421 G - Increase to make it Increasing

[問題ページ](https://atcoder.jp/contests/abc421/tasks/abc421_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：隣との差を、最小費用流で直す**

## 問題の要約

数列 A に、「決まった区間 [L_i, R_i] の全部の数に 1 を足す」操作を何回でも行えます。A を小さい順（同じ数が続いてもよい）にするための、最小の回数を求めてください（できなければ −1）。

- N, M, A_i ≤ 300

## 考え方

### 差で考える

隣との差 `d_i = A_{i+1} − A_i`（i = 1〜N−1）が、全部 0 以上になればよいです。

区間 [L, R] に 1 を足すと、差は2か所だけ変わります。

- `d_{L−1}` が 1 増える（L = 1 のときは、変わる所がない）
- `d_R` が 1 減る（R = N のときは、変わる所がない）

つまり、**「場所 R から場所 L − 1 へ、差を 1 運ぶ」**操作です。R = N のときは、外（いくらでもある）から運んでこられます。

### 最小費用流

- 差がプラスの場所：その分だけ、出せる
- 差がマイナスの場所：その分だけ、もらわなければならない
- 操作 i：R_i → L_i − 1 の辺。何回でも使え、1回の費用は 1

これは「**最小費用流**」です。もらう必要のある合計を全部流せれば、費用が答えです。流せなければ −1 です。

### 流し方

費用が一番安い道を探すことを、くり返します。費用は 0 か ±1 なので、道の長さは多くても数百通りです。同じ長さの道は、まとめて流します（最短の道だけを使う最大流を、**Dinic 法**と同じように求める）。

マイナスの費用の辺が出てくるので、**ポテンシャル**を使って 0 以上に直し、ダイクストラ法で距離を求めます。

## 小さい例で確認

入力
```text
4 3
4 2 3 3
2 2
3 4
3 3
```

出力
```text
3
```

2 番目に 2 回、3〜4 番目に 1 回足すと (4, 4, 4, 4) になります。

## コード

```python
import sys
from heapq import heappush, heappop
sys.setrecursionlimit(10**5)


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A = [0] + data[2:2 + N]
    # 頂点 1 〜 N-1: 差の場所、N: 外（いくらでも出せる）、0: 出発点、N + 1: 終点
    INF = 1 << 60
    graph = [[] for _ in range(N + 2)]  # [行き先, 残りの量, 費用, 逆向きの辺の番号]

    def add(u, v, capacity, cost):
        graph[u].append([v, capacity, cost, len(graph[v])])
        graph[v].append([u, 0, -cost, len(graph[u]) - 1])

    need = 0
    for i in range(1, N):
        d = A[i + 1] - A[i]
        if d > 0:
            add(0, i, d, 0)
        elif d < 0:
            add(i, N + 1, -d, 0)
            need -= d
    add(0, N, INF, 0)
    for l, r in set(zip(data[2 + N::2], data[3 + N::2])):
        if l > 1:
            add(r, l - 1, INF, 1)
    goal = N + 1
    potential = [0] * (N + 2)
    flow = cost = 0
    while flow < need:
        # ダイクストラ法
        dist = [INF] * (N + 2)
        dist[0] = 0
        heap = [(0, 0)]
        while heap:
            d, v = heappop(heap)
            if d > dist[v]:
                continue
            for u, c, w, _ in graph[v]:
                e = d + w + potential[v] - potential[u]
                if c > 0 and e < dist[u]:
                    dist[u] = e
                    heappush(heap, (e, u))
        if dist[goal] >= INF:
            print(-1)
            return
        for v in range(N + 2):
            potential[v] += min(dist[v], dist[goal])
        # 費用が一番安い道だけを使って、流せるだけ流す
        while True:
            level = [-1] * (N + 2)
            level[0] = 0
            queue = [0]
            for v in queue:
                for u, c, w, _ in graph[v]:
                    if c > 0 and level[u] < 0 and w + potential[v] == potential[u]:
                        level[u] = level[v] + 1
                        queue.append(u)
            if level[goal] < 0:
                break
            place = [0] * (N + 2)

            def push(v, f):
                if v == goal:
                    return f
                while place[v] < len(graph[v]):
                    e = graph[v][place[v]]
                    u, c, w, back = e
                    if c > 0 and level[u] == level[v] + 1 and w + potential[v] == potential[u]:
                        x = push(u, min(f, c))
                        if x:
                            e[1] -= x
                            graph[u][back][1] += x
                            return x
                    place[v] += 1
                return 0

            while True:
                f = push(0, INF)
                if f == 0:
                    break
                flow += f
                cost += f * potential[goal]
    print(cost)


main()
```

計算量：（費用の種類）×（最大流）。N, M ≤ 300 なので小さい

## 間違えやすいところ

- 操作を何回行ってもよいので、操作の辺の量は無限大です。

## 覚えておきたいこと

「区間に足す」操作は、差で見ると**2か所の間で 1 を運ぶ**操作。運ぶ費用の最小は、最小費用流。
