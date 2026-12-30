# ABC259 G - Grid Card Game

[問題ページ](https://atcoder.jp/contests/abc259/tasks/abc259_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両方選ぶと引かれる → 最小カット**

## 問題の要約

H×W のカードがあり、いくつかの行と列を選びます。選んだ行か列に入るカードの数の合計が得点です。ただし、マイナスのカードが、選んだ行と列の両方に入ってはいけません。得点の最大値を求めてください。

- H, W ≤ 100

## 考え方

行の合計を R_i、列の合計を C_j とします。得点は、

```
選んだ行の R_i の合計 + 選んだ列の C_j の合計 − (行も列も選んだカードの A_ij の合計)
```

です（両方選ぶと2回数えるため）。マイナスのカードは、両方選ぶと「無限に引かれる」と考えます。

合計がマイナスの行や列は、選んでも得になりません。プラスのものだけを考えます。

### 最小カット

まずプラスの行と列を全部もらったことにして、**あきらめる分**を最小にします。

- 行 i をあきらめる → R_i を失う
- 列 j をあきらめる → C_j を失う
- 両方選ぶ → A_ij（マイナスなら無限）を失う

「始点 → 行 i（R_i）」「列 j → 終点（C_j）」「行 i → 列 j（A_ij か無限）」という容量の辺を張ると、失う分の最小は**最小カット**になり、**最大流**で求まります。

## 小さい例で確認

入力
```text
2 2
3 -1
2 4
```

出力
```text
9
```

合計の行は 2, 6、列は 5, 3 です。行2と列1を選ぶと 3 + 2 + 4 = 9 です。

## コード

```python
import sys
sys.setrecursionlimit(10**5)


class MaxFlow:  # Dinic 法
    def __init__(self, n):
        self.n = n
        self.graph = [[] for _ in range(n)]

    def add(self, u, v, cap):
        self.graph[u].append([v, cap, len(self.graph[v])])
        self.graph[v].append([u, 0, len(self.graph[u]) - 1])

    def dfs(self, v, t, f):
        if v == t:
            return f
        sent = 0
        while self.it[v] < len(self.graph[v]):
            edge = self.graph[v][self.it[v]]
            to, cap, rev = edge
            if cap > 0 and self.level[to] == self.level[v] + 1:
                d = self.dfs(to, t, min(f - sent, cap))
                if d > 0:
                    edge[1] -= d
                    self.graph[to][rev][1] += d
                    sent += d
                    if sent == f:
                        return sent
            self.it[v] += 1
        return sent

    def run(self, s, t):
        total = 0
        while True:
            self.level = [-1] * self.n
            self.level[s] = 0
            queue = [s]
            for v in queue:
                for to, cap, _ in self.graph[v]:
                    if cap > 0 and self.level[to] < 0:
                        self.level[to] = self.level[v] + 1
                        queue.append(to)
            if self.level[t] < 0:
                return total
            self.it = [0] * self.n
            total += self.dfs(s, t, 10**18)


H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]
R = [sum(row) for row in A]
C = [sum(col) for col in zip(*A)]
flow = MaxFlow(H + W + 2)
s, t = H + W, H + W + 1
total = 0
for i in range(H):
    if R[i] > 0:
        total += R[i]
        flow.add(s, i, R[i])
for j in range(W):
    if C[j] > 0:
        total += C[j]
        flow.add(H + j, t, C[j])
for i in range(H):
    for j in range(W):
        if R[i] > 0 and C[j] > 0 and A[i][j] != 0:
            flow.add(i, H + j, A[i][j] if A[i][j] > 0 else 10**15)
print(total - flow.run(s, t))
```

計算量：最大流1回（頂点 H + W、辺 HW）

## 間違えやすいところ

- 何も選ばなければ 0 点なので、答えは 0 以上です。

## 覚えておきたいこと

「A と B を両方選ぶと損」という形の選び方は、**最小カット**に直せる。
