# ABC399 G - Colorful Spanning Tree

[問題ページ](https://atcoder.jp/contests/abc399/tasks/abc399_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：色の区間をしゃくとりで動かし、マトロイド交差を直していく**

## 問題の要約

N 頂点のグラフの辺に、色 1〜C が付いています。色 i の辺は A_i 本までしか使えません。「色 L〜R の辺だけで、条件を満たす全域木が作れる」という (L, R) の個数を求めてください。

- N ≤ 150、C ≤ 300、A の合計 ≤ 300、M ≤ 5×10^5

## 考え方

### 辺を減らす

同じ色の辺だけで輪ができているなら、そのうち1本はいりません。だから、色ごとに、輪のない辺（全域森）だけを残せばよいです。1色につき 149 本以下になります。

### しゃくとり

色の範囲を広げるほど作りやすくなります。だから、L を増やすと、必要な R も増えていくだけです。色 R を加えたり、色 L を除いたりしながら、「今の範囲で作れる、一番大きい森」を直していきます。

### 森を1本増やす

「輪がない」と「色ごとの本数の制限」の2つを同時に満たす、一番大きい辺の集合を求める問題は、**マトロイド交差**といいます。次のような入れかえの列を、幅優先探索で探します。

1. 加えても輪ができない辺 e を考える。e の色に余裕があれば、加えて終わり
2. 余裕がなければ、同じ色の、今使っている辺 f を1本外す
3. f を外すと、森が2つに切れる。その2つを結ぶ、別の辺 e' を加える。e' の色に余裕があれば終わり。なければ 2 へ

一番短い列で入れかえれば、正しく1本増えることが知られています。同じ色には1回だけ来ればよいので、色ごとに「どの辺で来たか」を覚えます。

増える回数は、全部で 450 回以下です。3 で「f を外したとき、両側を結ぶ辺」を探すのは、頂点に**深さ優先探索の順番**を付けておき、「片方のはしだけが、f の下の部分に入る」辺を numpy で調べます。

## 小さい例で確認

入力
```text
3 4 3
1 1 1
1 2 1
2 3 1
1 3 2
2 3 3
```

出力
```text
3
```

(1, 2), (1, 3), (2, 3) で作れます。色 1 だけでは、1本しか使えません。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, C = data[:3]
    A = data[3:3 + C]
    by_color = [[] for _ in range(C)]
    p = 3 + C
    for i in range(p, p + 3 * M, 3):
        by_color[data[i + 2] - 1].append((data[i] - 1, data[i + 1] - 1))
    U, V, color, start = [], [], [], [0]
    for c in range(C):  # 色ごとに、輪のない辺だけを残す
        parent = list(range(N))
        for u, v in by_color[c]:
            x, y = u, v
            while parent[x] != x:
                x = parent[x]
            while parent[y] != y:
                y = parent[y]
            if x != y:
                parent[x] = y
                U.append(u)
                V.append(v)
                color.append(c)
        start.append(len(U))
    u_all, v_all = np.array(U, dtype=np.int64), np.array(V, dtype=np.int64)
    c_all = np.array(color, dtype=np.int64)
    used = [set() for _ in range(C)]  # 色ごとの、今使っている辺

    def augment(L, R):  # 色 L 〜 R で、1 本増やせるか
        graph = [[] for _ in range(N)]
        for c in range(L, R + 1):
            for e in used[c]:
                graph[U[e]].append((V[e], e))
                graph[V[e]].append((U[e], e))
        # 森に、深さ優先探索の順番を付ける
        enter = [-1] * N
        group = [0] * N
        below = {}  # 辺 -> その下の部分の、順番の範囲
        time = 0
        for s in range(N):
            if enter[s] >= 0:
                continue
            stack = [(s, -1, False)]
            while stack:
                v, e, done = stack.pop()
                if done:
                    below[e] = (enter[v], time)
                    continue
                enter[v] = time
                group[v] = s
                time += 1
                if e >= 0:
                    stack.append((v, e, True))
                for u, f in graph[v]:
                    if f != e:
                        stack.append((u, f, False))
        a, b = start[L], start[R + 1]
        enter = np.array(enter, dtype=np.int16)
        group = np.array(group)
        us, vs, cs = u_all[a:b], v_all[a:b], c_all[a:b]
        x, y = enter[us], enter[vs]
        number = np.arange(a, b)  # まだ調べる辺の番号
        reached = np.zeros(C, dtype=bool)
        came = {}  # 色 -> (その色に来た辺, その前に外した辺)
        queue = []
        found = np.flatnonzero(group[us] != group[vs])
        before = -1
        k = 0
        while True:
            # 色ごとに、辺を1本だけ選ぶ
            for c, e in dict(zip(cs[found].tolist(), number[found].tolist())).items():
                if c in came:
                    continue
                came[c] = (e, before)
                if len(used[c]) < A[c]:  # 余裕がある：入れかえを行う
                    while True:
                        e, f = came[c]
                        used[c].add(e)
                        if f < 0:
                            return True
                        c = color[f]
                        used[c].remove(f)
                queue.extend(used[c])
            if k == len(queue):
                return False
            before = queue[k]
            k += 1
            if len(found):  # もう来た色の辺は、調べなくてよい
                reached[cs[found]] = True
                left = np.flatnonzero(~reached[cs])
                x, y, cs, number = x[left], y[left], cs[left], number[left]
            low, high = below[before]
            cross = ((x >= low) & (x < high)) != ((y >= low) & (y < high))
            found = np.flatnonzero(cross)

    ans = 0
    size = 0
    R = -1
    for L in range(C):
        while size < N - 1 and R + 1 < C:
            R += 1
            while size < N - 1 and augment(L, R):
                size += 1
        if size < N - 1:
            break
        ans += C - R
        size -= len(used[L])
        used[L].clear()
        while size < N - 1 and L < R and augment(L + 1, R):
            size += 1
    print(ans)


main()
```

計算量：約 1000 回の幅優先探索（1回は、最大で 149 × 残した辺の数）

## 間違えやすいところ

- (L, R) ごとに最初から求め直すと、間に合いません。
- 入れかえの列は、一番短いものを使わないと、輪ができてしまうことがあります。

## 覚えておきたいこと

「輪がない」と「種類ごとの本数制限」の両方は、**マトロイド交差**。範囲を動かすときは、前の答えを直して使う。
