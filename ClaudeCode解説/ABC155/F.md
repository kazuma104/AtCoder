# ABC155 F - Perils in Parallel

[問題ページ](https://atcoder.jp/contests/abc155/tasks/abc155_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：差をとってグラフにする**

## 問題の要約

数直線上の N 個の爆弾が、オンかオフになっています。M 本のコードは、それぞれ範囲 L〜R の全部の爆弾のオン・オフを切り替えます。全部オフにするコードの組を1つ答えてください（無理なら −1）。

- N ≤ 10^5、M ≤ 2×10^5

## 考え方

### 隣との差を見る

爆弾を座標の順に並べます。両端の外側に「オフの爆弾」があると考え、**隣と状態が違うか**（0 か 1）を N+1 個の境目について調べます。全部オフにすることは、境目を全部 0 にすることと同じです。

コードを切って範囲を切り替えると、変わるのは範囲の**両端の2つの境目だけ**です。

### グラフの問題になる

境目を頂点、コードを辺と考えます。辺を選ぶと、両端の頂点の 0/1 が切り替わります。全部 0 にするように辺を選びます。

つながった部分ごとに、木を1つ取り出して（余った辺は使わない）、**葉から順に**決めます。葉の値が 1 なら、親への辺を使います。すると葉は 0 になり、親の値が切り替わります。

最後に根が 1 のまま残ったら、不可能です。

## 小さい例で確認

入力
```text
3 4
5 1
10 1
8 0
1 10
4 5
6 7
8 9
```

出力
```text
2
1 4
```

コード1で全部切り替えると、5 と 10 がオフ、8 がオン。コード4で 8 をオフにします。

## コード

```python
import sys
from bisect import bisect_left, bisect_right
input = sys.stdin.readline

N, M = map(int, input().split())
bombs = sorted(tuple(map(int, input().split())) for _ in range(N))
A = [a for a, b in bombs]
B = [0] + [b for a, b in bombs] + [0]
diff = [B[i] ^ B[i + 1] for i in range(N + 1)]  # 境目 0〜N

graph = [[] for _ in range(N + 1)]
for j in range(1, M + 1):
    L, R = map(int, input().split())
    l = bisect_left(A, L)
    r = bisect_right(A, R)
    if l != r:  # 範囲に爆弾がある
        graph[l].append((r, j))
        graph[r].append((l, j))

seen = [False] * (N + 1)
answer = []
possible = True
for root in range(N + 1):
    if seen[root]:
        continue
    seen[root] = True
    order = [(root, 0, 0)]  # (頂点, 親, 親への辺)
    for v, parent, edge in order:
        for u, j in graph[v]:
            if not seen[u]:
                seen[u] = True
                order.append((u, v, j))
    for v, parent, edge in reversed(order[1:]):  # 葉から順に
        if diff[v] == 1:
            answer.append(edge)
            diff[parent] ^= 1
    if diff[root] == 1:
        possible = False

if possible:
    print(len(answer))
    print(*sorted(answer))
else:
    print(-1)
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 答えは何通りもあり、条件を満たせばどれでも正解です。

## 覚えておきたいこと

「区間を切り替える」操作は、**隣との差**をとると2点だけの操作になる。
