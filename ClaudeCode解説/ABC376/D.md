# ABC376 D - Cycle

[問題ページ](https://atcoder.jp/contests/abc376/tasks/abc376_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1から出て、1にもどる辺を持つ頂点を探す**

## 問題の要約

有向グラフで、頂点 1 を含む閉路のうち、辺の本数が最小のものの本数を求めてください（なければ −1）。

- N, M ≤ 2×10^5

## 考え方

頂点 1 を含む閉路は、「1 から v まで行って、辺 v → 1 でもどる」形です。だから、長さは `（1 から v までの最短の本数） + 1` の最小です。

1 から**幅優先探索**をして、距離の近い順に頂点を見ていき、初めて「1 へ行く辺」が見つかったら、その距離 + 1 が答えです。

## 小さい例で確認

入力
```text
3 3
1 2
2 3
3 1
```

出力
```text
3
```

1 → 2 → 3 → 1 です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)


def solve():
    dist = [-1] * (N + 1)
    dist[1] = 0
    queue = [1]
    for v in queue:
        for u in graph[v]:
            if u == 1:
                return dist[v] + 1
            if dist[u] < 0:
                dist[u] = dist[v] + 1
                queue.append(u)
    return -1


print(solve())
```

計算量：O(N + M)

## 間違えやすいところ

- 1 を通らない閉路は数えません。

## 覚えておきたいこと

「ある頂点を通る最短の閉路」は、**そこから幅優先探索をして、もどる辺を探す**。
