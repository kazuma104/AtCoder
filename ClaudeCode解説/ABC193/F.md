# ABC193 F - Zebraness

[問題ページ](https://atcoder.jp/contests/abc193/tasks/abc193_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：市松模様に反転して最小カット**

## 問題の要約

N×N のマス目に、黒・白・未定のマスがあります。未定のマスを塗って、「隣り合う黒と白の組」の数を最大にしてください。

- N ≤ 100

## 考え方

### 市松模様に反転する

チェス盤のように、1つおきのマスの色を**反転**します。すると、隣り合うマスについて

- 元の色が違う ⇔ 反転後は**同じ**

となります。つまり、「反転後に、違う色で隣り合う組を最小にする」問題になります。

```
答え = 隣り合う組の総数 − 違う組の最小数
```

### 最小カット

「黒を入口側、白を出口側に分け、境目で切る線の数を最小にする」のは、**最小カット**という問題です。最小カットの大きさは、入口から出口へ流せる水の量の最大（**最大流**）と同じになります。

- 入口 S：黒のマスを全部まとめたもの
- 出口 T：白のマスを全部まとめたもの
- 隣り合うマスの間に、容量1の（両方向の）辺

最大流は、「BFS で距離を求める → 距離が1ずつ増える道だけに DFS で流す」を繰り返す方法（Dinic 法）で求めます。

計算が重いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
BB
BW
```

出力
```text
2
```

未定のマスはないので、そのまま数えて2組です。

## コード

```python
import sys


def main():
    N = int(sys.stdin.readline())
    S, T = N * N, N * N + 1

    # マスの番号。黒は全部 S、白は全部 T にまとめる
    node = []
    for i in range(N):
        for j, c in enumerate(sys.stdin.readline().strip()):
            if c == "?":
                node.append(i * N + j)
            elif (c == "B") == ((i + j) % 2 == 0):  # 反転後に黒
                node.append(S)
            else:
                node.append(T)

    # 辺 e の逆向きは e ^ 1
    graph = [[] for _ in range(N * N + 2)]
    to, cap = [], []
    for v in range(N * N):
        for u in ([v + 1] if v % N < N - 1 else []) + ([v + N] if v < N * N - N else []):
            a, b = node[v], node[u]
            if a != b:
                graph[a].append(len(to))
                to.append(b)
                cap.append(1)
                graph[b].append(len(to))
                to.append(a)
                cap.append(1)

    flow = 0
    while True:
        # BFS で S からの距離を求める
        level = [-1] * len(graph)
        level[S] = 0
        queue = [S]
        for v in queue:
            for e in graph[v]:
                if cap[e] and level[to[e]] < 0:
                    level[to[e]] = level[v] + 1
                    queue.append(to[e])
        if level[T] < 0:
            break
        # 距離が 1 ずつ増える道に、1 ずつ流す
        used = [0] * len(graph)  # 調べ終わった辺の数
        path = []
        v = S
        while True:
            if v == T:
                for e in path:
                    cap[e] -= 1
                    cap[e ^ 1] += 1
                flow += 1
                path = []
                v = S
            elif used[v] < len(graph[v]):
                e = graph[v][used[v]]
                if cap[e] and level[to[e]] == level[v] + 1:
                    path.append(e)
                    v = to[e]
                else:
                    used[v] += 1
            elif path:  # 行き止まりなので1つ戻る
                e = path.pop()
                v = to[e ^ 1]
                used[v] += 1
            else:
                break
    print(2 * N * (N - 1) - flow)


main()
```

計算量：最大流の計算（頂点 N²、辺 2N²）

## 間違えやすいところ

- 「違う組を最大に」のままでは、最小カットの形になりません。市松模様の反転がカギです。

## 覚えておきたいこと

マス目の「隣と違う」は、**市松模様に反転**すると「隣と同じ」に変わる。
