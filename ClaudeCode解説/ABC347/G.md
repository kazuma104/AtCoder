# ABC347 G - Grid Coloring 2

[問題ページ](https://atcoder.jp/contests/abc347/tasks/abc347_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：凸な差のコストは、最小カットで解ける**

## 問題の要約

N×N のマスに 0〜5 の数が書かれています。0 のマスを、好きな 1〜5 の数に変えられます。隣り合うマスの「差の2乗」の合計を最小にする変え方を、1つ答えてください。

- N ≤ 20

## 考え方

### 0 のままにはしない

0 を残すより、1 に変える方が、差が小さくなるか同じです（まわりは 0〜5 で、1 以上の相手には近づき、0 の相手も同時に 1 にできる）。だから、全部のマスが 1〜5 だとしてよいです。

### 最小カットにする

マスごとに、「値が 2 以上か」「3 以上か」「4 以上か」「5 以上か」という**4つの頂点**を作ります。始点側にあるとき「はい」とします。

- 「k + 1 以上」なら「k 以上」：矛盾しないように、無限の容量の辺を張る
- 最初から数が決まっているマス：始点側か終点側に、無限の容量で固定する

### 差の2乗

隣り合うマスの値を p, q とします。`p > q` のとき、コストを、

```
(p − q)² = Σ （p ≥ a かつ q < b となる (a, b) の組のコスト）
```

の形にします。

- a = b のときコスト 1：p と q の間の数だけあり、`p − q` 個
- b < a のときコスト 2：`(p − q)(p − q − 1) ÷ 2` 個

合計は `(p − q) + (p − q)(p − q − 1)` = `(p − q)²` で、ぴったりです。だから、「p の a 以上」から「q の b 以上」へ、a = b なら容量 1、a > b なら容量 2 の辺を張ります。

最小カットを**最大流**（Dinic 法）で求め、始点側に残った頂点から、値を決めます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
0 0 0
0 0 0
0 0 0
```

出力
```text
（省略）答えは何通りもあります。例：全部を 1 にする
```

全部同じ数にすれば、コストは 0 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:]
    INF = 10**9
    s = 4 * N * N
    t = s + 1
    graph = [[] for _ in range(t + 1)]  # 辺の番号
    to = []
    cap = []

    def add(u, v, c, back=0):
        graph[u].append(len(to))
        to.append(v)
        cap.append(c)
        graph[v].append(len(to))
        to.append(u)
        cap.append(back)

    for i in range(N * N):
        for k in range(4):  # 頂点 4i + k は「値が k + 2 以上」
            v = 4 * i + k
            if k < 3:
                add(v + 1, v, INF)
            if A[i] > 0:
                if A[i] >= k + 2:
                    add(s, v, INF)
                else:
                    add(v, t, INF)
        x, y = divmod(i, N)
        for j in ([i + 1] if y + 1 < N else []) + ([i + N] if x + 1 < N else []):
            for a in range(4):
                add(4 * i + a, 4 * j + a, 1, 1)
                for b in range(a):
                    add(4 * i + a, 4 * j + b, 2)
                    add(4 * j + a, 4 * i + b, 2)

    while True:  # Dinic 法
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
        path = []  # 今の道の辺
        v = s
        while True:
            if v == t:
                f = min(cap[e] for e in path)
                for e in path:
                    cap[e] -= f
                    cap[e ^ 1] += f
                k = next(k for k, e in enumerate(path) if cap[e] == 0)
                v = to[path[k] ^ 1]
                del path[k:]
                continue
            while index[v] < len(graph[v]):
                e = graph[v][index[v]]
                if cap[e] and level[to[e]] == level[v] + 1:
                    break
                index[v] += 1
            if index[v] < len(graph[v]):
                path.append(e)
                v = to[e]
            elif path:
                level[v] = -1
                v = to[path.pop() ^ 1]
            else:
                break

    # 始点側にある頂点の数から、値を決める
    for i in range(N):
        print(*[1 + sum(level[4 * (i * N + j) + k] >= 0 for k in range(4)) for j in range(N)])


main()
```

計算量：最大流の計算（頂点 4N²、辺 約 32N²）

## 間違えやすいところ

- 差の絶対値なら a = b の辺だけで表せますが、2乗では a > b の辺も必要です。

## 覚えておきたいこと

値が少なく、隣との差のコストが**凸**（だんだん増え方が大きくなる）なら、「k 以上か」の頂点を作って最小カット。
