# ABC239 G - Builder Takahashi

[問題ページ](https://atcoder.jp/contests/abc239/tasks/abc239_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：頂点を2つに分けて最小カット**

## 問題の要約

グラフのいくつかの頂点に壁を建てて、頂点 1 から N へ行けなくします。頂点 i の壁は c_i 円です。最小の金額と、壁を建てる頂点を1つ答えてください。

- N ≤ 100

## 考え方

### 最小カット

「道を切るために、合計が最小になるように辺を選ぶ」問題を**最小カット**といいます。最小カットの大きさは、**最大流**と同じです。

ここでは辺ではなく**頂点**を切るので、頂点 v を「入口」と「出口」の2つに分け、入口 → 出口の辺に容量 c_v を付けます。もともとの辺は切れないので、容量を無限大にします。

### 切る頂点を求める

最大流を流した後、まだ流せる辺だけで頂点 1 から行ける所を調べます。「入口には行けるが、出口には行けない」頂点が、壁を建てる頂点です。

最大流は、行ける道を幅優先探索で見つけて流すことを繰り返します（1つの道で、どれかの頂点がいっぱいになる）。

## 小さい例で確認

入力
```text
3 2
1 2
2 3
0 7 0
```

出力
```text
7
1
2
```

頂点2に建てるしかありません。

## コード

```python
import sys
from collections import deque


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M = data[0], data[1]
    c = data[2 + 2 * M:]
    INF = 10**15
    V = 2 * N  # 入口 v、出口 v + N
    cap = [dict() for _ in range(V)]  # cap[a][b] = あと流せる量
    for v in range(N):
        cap[v][v + N] = c[v] if 0 < v < N - 1 else INF
        cap[v + N][v] = 0
    for i in range(M):
        a, b = data[2 + 2 * i] - 1, data[3 + 2 * i] - 1
        for x, y in ((a, b), (b, a)):  # x の出口 → y の入口
            cap[x + N][y] = INF
            cap[y].setdefault(x + N, 0)

    S, T = 0, 2 * N - 1
    total = 0
    while True:
        before = [-1] * V
        before[S] = S
        queue = deque([S])
        while queue and before[T] < 0:
            v = queue.popleft()
            for to, x in cap[v].items():
                if x > 0 and before[to] < 0:
                    before[to] = v
                    queue.append(to)
        if before[T] < 0:
            break
        flow = INF
        v = T
        while v != S:
            flow = min(flow, cap[before[v]][v])
            v = before[v]
        v = T
        while v != S:
            cap[before[v]][v] -= flow
            cap[v][before[v]] += flow
            v = before[v]
        total += flow

    walls = [v + 1 for v in range(N) if before[v] >= 0 and before[v + N] < 0]
    print(total)
    print(len(walls))
    print(*walls)


main()
```

計算量：最大流（頂点 200、辺 10^4 ほど）

## 間違えやすいところ

- 頂点 1 と N には壁を建てられないので、容量を無限大にします。

## 覚えておきたいこと

**頂点を切る**問題は、頂点を入口と出口に分けて最小カット。
