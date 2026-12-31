# ABC222 F - Expensive Expense

[問題ページ](https://atcoder.jp/contests/abc222/tasks/abc222_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重み付きの直径**

## 問題の要約

木の道路に通行料、街に観光の費用 D_j があります。街 i から別の街 j への旅費は「道の通行料 + D_j」です。それぞれの i について、旅費の最大値を求めてください。

- N ≤ 2×10^5

## 考え方

街 j に、「長さ D_j の枝の先に、観光地 j'」が付いていると考えます。すると、旅費は「街 i から観光地 j' までの距離」になります。

木では、「一番遠い点」は必ず**直径の両端**のどちらかです。だから、観光地同士の一番遠い組 p', q' を見つければ、それぞれの街 i の答えは

```
max( 距離(i, p) + D_p,  距離(i, q) + D_q )
```

です。ただし、自分自身へは行けないので、i = p のときは q だけ、i = q のときは p だけを使います。

### p と q の見つけ方

1. 街 1 から `距離 + D` が最大の街を p とする
2. p から（p 以外で）`距離 + D` が最大の街を q とする

## 小さい例で確認

入力
```text
3
1 2 3
2 3 4
5 1 2
```

出力
```text
9
8
12
```

街1からは街3へ 7+2 = 9、街2からは街1へ 3+5 = 8、街3からは街1へ 7+5 = 12 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N)]
for _ in range(N - 1):
    a, b, c = map(int, input().split())
    graph[a - 1].append((b - 1, c))
    graph[b - 1].append((a - 1, c))
D = list(map(int, input().split()))


def distances(start):
    dist = [-1] * N
    dist[start] = 0
    stack = [start]
    while stack:
        v = stack.pop()
        for to, c in graph[v]:
            if dist[to] < 0:
                dist[to] = dist[v] + c
                stack.append(to)
    return dist


def farthest(start):
    dist = distances(start)
    return max((i for i in range(N) if i != start), key=lambda i: dist[i] + D[i])


p = farthest(0)
q = farthest(p)
from_p = distances(p)
from_q = distances(q)
for i in range(N):
    best = 0
    if i != p:
        best = from_p[i] + D[p]
    if i != q:
        best = max(best, from_q[i] + D[q])
    print(best)
```

計算量：O(N)

## 間違えやすいところ

- 旅費は、行きと帰りで違います（着いた街の費用だけを足す）。

## 覚えておきたいこと

木の「一番遠い点」は、**直径の両端だけ**を調べればよい。
