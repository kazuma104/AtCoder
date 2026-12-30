# ABC445 G - Knight Placement

[問題ページ](https://atcoder.jp/contests/abc445/tasks/abc445_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2色に分かれるマスの、最大の独立集合**

## 問題の要約

N×N のマス目に、できるだけ多くのコマを置きます。コマのあるマスから、縦に A・横に B（またはその逆）離れたマスには、コマを置けません。壁にも置けません。置き方を1つ求めてください。

- N ≤ 300

## 考え方

マスを頂点、「同時に置けない組」を辺としたグラフの、**最大独立集合**を求める問題です。普通はむずかしいですが、グラフが**二部グラフ**（2色に分けられる）なら解けます。

### 2色に分ける

A と B の最大公約数を g とし、`a = A ÷ g`、`b = B ÷ g` とします。マス (i, j) に対して、`p = i ÷ g`、`q = j ÷ g`（切り捨て）とすると、コマの動きで p, q は、a と b だけ動きます。a と b は両方偶数ではないので、

- a + b が奇数：`p + q` の偶奇が必ず変わる
- a も b も奇数：`p` の偶奇が必ず変わる

どちらの場合も2色に分けられます。

### 最大マッチングから作る

二部グラフの最大独立集合は、「頂点の数 − **最大マッチング**」です。最大マッチングは、短い増加道をまとめて見つける方法（**ホップクロフト–カープ**）で求めます。

置き方は、片方の色（左）の、マッチしていない頂点から、「マッチしていない辺で右へ、マッチした辺で左へ」と交互にたどって作ります。

- 左の頂点：着いたものを選ぶ
- 右の頂点：着かなかったものを選ぶ

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 1 2
...
.#.
...
```

出力
```text
.o.
o#o
.o.
```

桂馬の動きで、まわりの 8 マスが 1 つの輪になるので、4 個までです。（答えはいくつかあります。）

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    N, A, B = int(data[0]), int(data[1]), int(data[2])
    S = data[3:]
    g, y = B, A
    while y:
        g, y = y, g % y
    odd = (A // g + B // g) % 2 == 1

    def color(i, j):
        return (i // g + j // g) % 2 if odd else i // g % 2

    moves = sorted({(s * x, t * y) for x, y in ((A, B), (B, A)) for s in (1, -1) for t in (1, -1)})
    graph = [[] for _ in range(N * N)]
    left = []
    for i in range(N):
        for j in range(N):
            if S[i][j] == "." and color(i, j) == 0:
                v = i * N + j
                left.append(v)
                for x, y in moves:
                    p, q = i + x, j + y
                    if 0 <= p < N and 0 <= q < N and S[p][q] == ".":
                        graph[v].append(p * N + q)
    match = [-1] * (N * N)
    for v in left:  # まず、簡単に組めるものを組む
        for u in graph[v]:
            if match[u] < 0:
                match[u], match[v] = v, u
                break
    while True:
        # 幅優先探索で、左の頂点の深さを決める
        depth = [-1] * (N * N)
        queue = [v for v in left if match[v] < 0]
        for v in queue:
            depth[v] = 0
        found = False
        for v in queue:
            for u in graph[v]:
                w = match[u]
                if w < 0:
                    found = True
                elif depth[w] < 0:
                    depth[w] = depth[v] + 1
                    queue.append(w)
        if not found:
            break
        # 深さの順に進む増加道を、重ならないように見つける
        place = [0] * (N * N)
        for s in left:
            if match[s] >= 0:
                continue
            path = [s]
            while path:
                v = path[-1]
                if place[v] == len(graph[v]):
                    path.pop()
                    continue
                u = graph[v][place[v]]
                place[v] += 1
                w = match[u]
                if w < 0:
                    while path:  # 組を入れかえる
                        v = path.pop()
                        u, match[v] = match[v], u
                        match[graph[v][place[v] - 1]] = v
                    break
                if depth[w] == depth[v] + 1:
                    path.append(w)
    ans = [list(row) for row in S]
    reached = [False] * (N * N)  # 着いた右の頂点（queue は、着いた左の頂点）
    for v in queue:
        ans[v // N][v % N] = "o"
        for u in graph[v]:
            reached[u] = True
    for i in range(N):
        for j in range(N):
            if S[i][j] == "." and color(i, j) == 1 and not reached[i * N + j]:
                ans[i][j] = "o"
    print("\n".join(map("".join, ans)))


main()
```

計算量：O(E √V)（V = N²、E = 8N²）

## 間違えやすいところ

- A = 0 のときや A = B のときは、同じ動きが重なります。

## 覚えておきたいこと

マス目の「同時に置けない」問題は、**2色に分けられるか**を調べ、最大マッチングから独立集合を作る。
