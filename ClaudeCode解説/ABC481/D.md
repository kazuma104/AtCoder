# ABC481 D - Autopilot

[問題ページ](https://atcoder.jp/contests/abc481/tasks/abc481_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：コスト 0 の辺と 1 の辺の最短路**

## 問題の要約

N 個の惑星と、M 本の一方通行の航路があります。今いる惑星から直接行ける惑星のうち、番号が最小の惑星へは燃料 0、ほかの好きな惑星へは燃料 1 で移動できます。S から T への燃料の最小を求めてください。

- N, M ≤ 2×10^5

## 考え方

惑星ごとに、行ける先の中で番号が最小のものへの辺を**コスト 0**、ほかを**コスト 1** とすれば、ふつうの最短路の問題です。

コストが 0 と 1 だけのときは、**0-1 幅優先探索**を使えます。両はしに入れられるキュー（deque）で、

- コスト 0 で行ける頂点は、**先頭**に入れる
- コスト 1 で行ける頂点は、**末尾**に入れる

こうすると、いつも距離の小さい順に取り出せます。

## 小さい例で確認

入力
```text
4 4 1 4
1 2
1 3
3 4
2 1
```

出力
```text
1
```

1 から 2 は 0 ですが、4 へ行くには、1 使って 3 へ行きます。

## コード

```python
import sys
from collections import deque


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, S, T = data[:4]
    graph = [[] for _ in range(N + 1)]
    for a, b in zip(data[4::2], data[5::2]):
        graph[a].append(b)
    INF = 1 << 30
    dist = [INF] * (N + 1)
    dist[S] = 0
    done = [False] * (N + 1)
    queue = deque([S])
    while queue:
        v = queue.popleft()
        if done[v] or not graph[v]:
            continue
        done[v] = True
        d = dist[v]
        first = min(graph[v])
        for u in graph[v]:
            if u == first:
                if d < dist[u]:
                    dist[u] = d
                    queue.appendleft(u)
            elif d + 1 < dist[u]:
                dist[u] = d + 1
                queue.append(u)
    print(dist[T] if dist[T] < INF else -1)


main()
```

計算量：O(N + M)

## 間違えやすいところ

- 番号が最小の惑星は、惑星ごとに1回だけ求めます。

## 覚えておきたいこと

コストが 0 と 1 だけの最短路は、**0-1 幅優先探索**。
