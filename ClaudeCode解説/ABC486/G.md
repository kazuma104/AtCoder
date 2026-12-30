# ABC486 G - Automaton Testing

[問題ページ](https://atcoder.jp/contests/abc486/tasks/abc486_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：足りない通り道を、最小費用流で足す**

## 問題の要約

N 個の頂点から、文字 a の辺と b の辺が 1 本ずつ出ています。頂点 1 から文字列 S の通りに進むとき、**全部の辺**を 1 回以上通るような、S の最短の長さを求めてください（なければ −1）。

- N の合計は 2000 以下

## 考え方

### 一筆書きにする

全部の 2N 本の辺を 1 回以上通る道を探します。辺を何回か増やして、**一筆書き**ができるようにすればよいです。

頂点 1 から始まり、どこかで終わる一筆書きができる条件は、全部の辺がつながっていて、どの頂点でも

```
（入る本数） + （始まりなら 1） = （出る本数） + （終わりなら 1）
```

となることです。

### 増やす辺

出る辺は、どの頂点も 2 本です。入る本数 + 始まり が 2 より多い頂点では、その分だけ、**もう一度**外へ出なければなりません。2 より少ない頂点では、その分だけ、もう一度入らなければなりません。

つまり、「多い頂点から、足りない頂点へ、辺に沿って流す」問題です。辺を 1 回通すごとに、費用が 1 かかります。終わりの頂点は 1 つだけ好きに選べるので、「どの頂点からも入れる、容量 1 の行き先」を加えます。これは**最小費用流**です。

- 頂点 1 から行けない頂点があれば、−1
- 全部を流せなければ、−1（一度出たらもどれない部分が、2 か所以上に分かれているときなど）
- 流せれば、答えは `2N + 費用`

### 計算

最短の道を求め（ダイクストラ法）、その道に流せるだけ流します。これをくり返します。流す量の合計は N + 1 以下です。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
2
1 2
2 2
2
1 1
1 2
```

出力
```text
4
-1
```

1つ目は a, b, a, b で、1→1→2→2→2 です。2つ目は、頂点 2 へ行けません。

## コード

```python
import sys
from heapq import heappush, heappop


def solve(N, A, B):
    seen = [False] * N
    seen[0] = True
    order = [0]
    for v in order:
        for u in (A[v], B[v]):
            if not seen[u]:
                seen[u] = True
                order.append(u)
    if len(order) < N:
        return -1
    S, E, T = N, N + 1, N + 2  # 流れの始まり、終わりの頂点を選ぶ所、流れの終わり
    graph = [[] for _ in range(N + 3)]
    to, cap, cost = [], [], []

    def add(u, v, c, w):
        graph[u].append(len(to))
        to.append(v)
        cap.append(c)
        cost.append(w)
        graph[v].append(len(to))
        to.append(u)
        cap.append(0)
        cost.append(-w)

    more = [-2] * N
    more[0] += 1
    BIG = 1 << 30
    for v in range(N):
        for u in (A[v], B[v]):
            more[u] += 1
            if u != v:
                add(v, u, BIG, 1)
        add(v, E, BIG, 0)
    add(E, T, 1, 0)
    need = 0
    for v in range(N):
        if more[v] > 0:
            add(S, v, more[v], 0)
            need += more[v]
        elif more[v] < 0:
            add(v, T, -more[v], 0)
    total = 0
    h = [0] * (N + 3)  # ポテンシャル（始まりからの距離）
    came = [0] * (N + 3)  # 最短の道で、最後に通った辺
    SHIFT = 12
    while need:
        dist = [BIG] * (N + 3)
        done = [False] * (N + 3)
        dist[S] = 0
        heap = [S]
        while heap and not done[T]:
            z = heappop(heap)
            d = z >> SHIFT
            stack = [z & 4095]  # 距離 d の頂点は、ヒープに入れずに続けて調べる
            while stack:
                v = stack.pop()
                if done[v]:
                    continue
                done[v] = True
                y = d + h[v]
                for e in graph[v]:
                    if cap[e]:
                        u = to[e]
                        x = y + cost[e] - h[u]
                        if x < dist[u]:
                            dist[u] = x
                            came[u] = e
                            if x == d:
                                stack.append(u)
                            else:
                                heappush(heap, x << SHIFT | u)
        far = dist[T]
        if far == BIG:
            return -1
        for v in range(N + 3):
            h[v] += dist[v] if dist[v] < far else far
        # 見つけた道に、流せるだけ流す
        path = []
        v = T
        while v != S:
            path.append(came[v])
            v = to[came[v] ^ 1]
        f = min(cap[e] for e in path)
        for e in path:
            cap[e] -= f
            cap[e ^ 1] += f
        total += f * h[T]
        need -= f
    return 2 * N + total


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N = data[p]
        A = [x - 1 for x in data[p + 1:p + 1 + 2 * N:2]]
        B = [x - 1 for x in data[p + 2:p + 2 + 2 * N:2]]
        p += 1 + 2 * N
        print(solve(N, A, B))


main()
```

計算量：O(流す回数 × N log N)

## 間違えやすいところ

- 終わりの頂点はどこでもよいので、必ずもどってくる必要はありません。

## 覚えておきたいこと

「全部の辺を通る最短」は、**一筆書きの条件に足りない分を、最小費用流で足す**（中国人郵便配達問題）。
