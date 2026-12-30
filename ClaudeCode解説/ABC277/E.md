# ABC277 E - Crystal Switches

[問題ページ](https://atcoder.jp/contests/abc277/tasks/abc277_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：スイッチの状態で頂点を2倍にする**

## 問題の要約

N 頂点 M 辺のグラフで、辺には「通れる」「通れない」があります。スイッチのある頂点でスイッチを押すと、全部の辺の状態が逆になります。頂点 1 から N まで行く最小の移動回数を求めてください（無理なら −1）。

- N, M ≤ 2×10^5

## 考え方

スイッチを押した回数が偶数か奇数かで、通れる辺が決まります。だから、状態を

```
(今いる頂点, スイッチを押した回数の偶奇)
```

の組にします。状態は 2N 個です。

- 移動：今の状態で通れる辺を使う（回数 +1）
- スイッチ：同じ頂点で、偶奇だけを変える（回数 +0）

重みが 0 か 1 なので、**0-1 BFS** を使います。両端キュー（deque）で、重み 0 の移動先は**前**に、重み 1 の移動先は**後ろ**に入れます。

## 小さい例で確認

入力
```text
3 2 1
1 2 1
2 3 0
2
```

出力
```text
2
```

2 へ行き、スイッチを押して 3 へ行きます。

## コード

```python
import sys
from collections import deque


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    # 頂点 v の、偶数回の状態を v、奇数回の状態を v + N とする
    graph = [[] for _ in range(2 * N)]
    for i in range(M):
        u, v, a = data[3 + 3 * i:6 + 3 * i]
        shift = 0 if a else N
        graph[u - 1 + shift].append(v - 1 + shift)
        graph[v - 1 + shift].append(u - 1 + shift)
    switch = [False] * N
    for s in data[3 + 3 * M:]:
        switch[s - 1] = True

    INF = 10**9
    dist = [INF] * (2 * N)
    dist[0] = 0
    queue = deque([0])
    while queue:
        v = queue.popleft()
        d = dist[v]
        if switch[v % N]:
            u = (v + N) % (2 * N)
            if dist[u] > d:
                dist[u] = d
                queue.appendleft(u)
        for u in graph[v]:
            if dist[u] > d + 1:
                dist[u] = d + 1
                queue.append(u)
    ans = min(dist[N - 1], dist[2 * N - 1])
    print(ans if ans < INF else -1)


main()
```

計算量：O(N + M)

## 間違えやすいところ

- 数えるのは移動の回数だけです。スイッチを押す回数は数えません。

## 覚えておきたいこと

「スイッチの状態」があるなら、**頂点 × 状態**のグラフを作る。
