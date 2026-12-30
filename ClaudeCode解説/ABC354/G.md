# ABC354 G - Select Strings

[問題ページ](https://atcoder.jp/contests/abc354/tasks/abc354_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：比べられない集まりの最大の重みは、最大流で求める**

## 問題の要約

N 個の文字列に価値 A_i があります。「どの2つも、一方がもう一方の部分文字列でない」ように選ぶとき、価値の合計の最大を求めてください。

- N ≤ 100、長さの合計 ≤ 5000

## 考え方

### 順序

「S_i が S_j の部分文字列」という関係を、i → j の矢印とします。i → j、j → k なら i → k も成り立ちます。同じ文字列同士は、番号の小さい方から大きい方への矢印だけにします。

選ぶのは、どの2つの間にも矢印がない集まり（**反鎖**）です。

### 最大流に直す

反鎖の重みの最大は、次の二部グラフの最大流を使って、

```
（A の合計） − （最大流）
```

で求まることが知られています（**ディルワースの定理**の重み付き版）。

- 始点 → 左の i（容量 A_i）
- 左の i → 右の j（i → j の矢印があるとき、容量は無限）
- 右の j → 終点（容量 A_j）

イメージは、「価値 A_i の頂点を A_i 個に分け、矢印の列（鎖）でおおうときの、鎖の最小の本数」です。流れ1つが、2つの鎖をつないで、本数を1つ減らします。鎖の1本からは1つしか選べないので、鎖の最小の本数が、反鎖の最大になります。

最大流は Dinic 法で計算します。

## 小さい例で確認

入力
```text
4
atcoder
at
coder
code
5 2 3 4
```

出力
```text
6
```

at と code で 2 + 4 = 6 です。

## コード

```python
import sys


def main():
    N = int(input())
    S = [input().strip() for _ in range(N)]
    A = list(map(int, input().split()))
    INF = 10**18
    s, t = 2 * N, 2 * N + 1
    graph = [[] for _ in range(t + 1)]
    to = []
    cap = []

    def add(u, v, c):
        graph[u].append(len(to))
        to.append(v)
        cap.append(c)
        graph[v].append(len(to))
        to.append(u)
        cap.append(0)

    for i in range(N):
        add(s, i, A[i])
        add(N + i, t, A[i])
        for j in range(N):
            if i != j and S[i] in S[j] and (S[i] != S[j] or i < j):
                add(i, N + j, INF)
    sys.setrecursionlimit(10000)

    def send(v, f):  # v から終点へ、f まで流す
        if v == t:
            return f
        used = 0
        while index[v] < len(graph[v]):
            e = graph[v][index[v]]
            u = to[e]
            if cap[e] and level[u] == level[v] + 1:
                x = send(u, min(f - used, cap[e]))
                cap[e] -= x
                cap[e ^ 1] += x
                used += x
                if used == f:
                    return used
            index[v] += 1
        return used

    flow = 0
    while True:
        level = [-1] * (t + 1)
        level[s] = 0
        queue = [s]
        for v in queue:
            for e in graph[v]:
                if cap[e] and level[to[e]] < 0:
                    level[to[e]] = level[v] + 1
                    queue.append(to[e])
        if level[t] < 0:
            break
        index = [0] * (t + 1)
        flow += send(s, INF)
    print(sum(A) - flow)


main()
```

計算量：最大流の計算（頂点 2N + 2、辺 N² 以下）

## 間違えやすいところ

- 同じ文字列が2つあるとき、両方向に矢印を張ると正しくなくなります。

## 覚えておきたいこと

「どの2つも比べられない集まり」の最大は、**ディルワースの定理**で最大流（最小の鎖の数）に直す。
