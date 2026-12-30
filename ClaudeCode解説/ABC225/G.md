# ABC225 G - X

[問題ページ](https://atcoder.jp/contests/abc225/tasks/abc225_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：燃やす埋める問題**

## 問題の要約

H×W のマスからいくつか選んでバツ印を付けます。得点は「選んだマスの数の合計 − C × 線の本数」です。斜めに続くバツ印は、1本の線で続けて書けます。得点の最大値を求めてください。

- H, W ≤ 100

## 考え方

### 線の本数

線は、「**斜め前のマスがバツでない**」バツ印のマスから始まります。だから、向きごとに、そのようなマスを数えれば線の本数です。

### 損を最小にする

全部のマスを選んで、合計をもらったと考え、そこから損を引きます。

- マス v を選ばない → `A_v` の損
- マス v を選び、斜め前のマス u を選ばない → `C` の損
- マス v を選び、斜め前がマス目の外 → `C` の損

「A を選び B を選ばないと損」という形は、**最小カット**で解けます。

- S 側 = 選ぶ、T 側 = 選ばない
- S → v に容量 A_v、v → u に容量 C、外なら v → T に容量 C

`答え = 合計 − 最小カット` で、最小カットは**最大流**と同じ大きさです。最大流は Dinic 法で求めます。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1 2 3
5 7
```

出力
```text
1
```

7 のマスだけ選ぶと、線は2本で 7 − 6 = 1 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    H, W, C = data[:3]
    A = data[3:]
    S, T = H * W, H * W + 1
    graph = [[] for _ in range(H * W + 2)]  # 辺の番号
    to = []
    cap = []

    def add(a, b, c):
        graph[a].append(len(to))
        to.append(b)
        cap.append(c)
        graph[b].append(len(to))
        to.append(a)
        cap.append(0)

    for i in range(H):
        for j in range(W):
            v = i * W + j
            add(S, v, A[v])
            outside = 0
            for nj in (j - 1, j + 1):
                if i > 0 and 0 <= nj < W:
                    add(v, (i - 1) * W + nj, C)
                else:
                    outside += C
            if outside:
                add(v, T, outside)

    flow = 0
    while True:
        # S からの距離を調べる
        level = [-1] * (H * W + 2)
        level[S] = 0
        queue = [S]
        for v in queue:
            for e in graph[v]:
                if cap[e] and level[to[e]] < 0:
                    level[to[e]] = level[v] + 1
                    queue.append(to[e])
        if level[T] < 0:
            break
        # 距離が 1 ずつ増える道に、流せるだけ流す
        used = [0] * (H * W + 2)
        path = []
        v = S
        while True:
            if v == T:
                f = min(cap[e] for e in path)
                flow += f
                for e in path:
                    cap[e] -= f
                    cap[e ^ 1] += f
                # 容量がなくなった最初の辺の手前まで戻る
                for k, e in enumerate(path):
                    if cap[e] == 0:
                        v = to[e ^ 1]
                        del path[k:]
                        break
                continue
            found = False
            while used[v] < len(graph[v]):
                e = graph[v][used[v]]
                if cap[e] and level[to[e]] == level[v] + 1:
                    found = True
                    break
                used[v] += 1
            if found:
                path.append(e)
                v = to[e]
            elif path:  # 行き止まりなので戻る
                e = path.pop()
                v = to[e ^ 1]
                used[v] += 1
            else:
                break
    print(sum(A) - flow)


main()
```

計算量：最大流（頂点 10^4、辺 4×10^4 ほど）

## 間違えやすいところ

- 斜めの線は2方向あり、それぞれ別に数えます。

## 覚えておきたいこと

「選ぶ・選ばない」と「片方だけ選ぶと損」は、**最小カット（燃やす埋める）**。
