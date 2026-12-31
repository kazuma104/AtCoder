# ABC191 E - Come Back Quickly

[問題ページ](https://atcoder.jp/contests/abc191/tasks/abc191_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最初の1歩を特別に**

## 問題の要約

一方通行の道があるグラフで、それぞれの町から出発して、1本以上の道を通って戻ってくる最短の時間を求めてください（無理なら −1）。

- N, M ≤ 2000

## 考え方

町ごとに**ダイクストラ法**を行います。N 回行っても、道が 2000 本しかないので間に合います。

注意するのは、出発する町の距離です。普通は最初から 0 ですが、ここで知りたいのは「1本以上通って戻ってくる」時間です。

そこで、最初は出発する町の距離を無限大のままにし、**出発する町から出る道の先**だけを、最初の候補に入れます。すると、出発する町に着いたときの距離が、そのまま答えになります。

計算の回数が多いので、**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
3 3
1 2 5
2 1 3
3 1 1
```

出力
```text
8
8
-1
```

1→2→1 で 8 です。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b, c = map(int, input().split())
    graph[a].append((b, c))


def walk(start):
    dist = {}  # 決まった距離
    heap = []
    for to, c in graph[start]:  # 最初の1歩
        heappush(heap, (c, to))
    while heap:
        d, v = heappop(heap)
        if v == start:
            return d
        if v in dist:
            continue
        dist[v] = d
        for to, c in graph[v]:
            if to not in dist:
                heappush(heap, (d + c, to))
    return -1


for start in range(1, N + 1):
    print(walk(start))
```

計算量：O(N(N + M) log M)

## 間違えやすいところ

- 自分に戻る道（A = B）があることもあります。

## 覚えておきたいこと

「1本以上使って戻る」は、**最初の1歩を先に**進めておく。
