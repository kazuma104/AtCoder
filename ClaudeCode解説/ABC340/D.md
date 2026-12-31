# ABC340 D - Super Takahashi Bros.

[問題ページ](https://atcoder.jp/contests/abc340/tasks/abc340_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ステージを頂点、クリアを辺とする最短距離**

## 問題の要約

ステージ i を A_i 秒でクリアすると i + 1 が、B_i 秒でクリアすると X_i が遊べるようになります。ステージ N を遊べるようになるまでの、最短の時間を求めてください。

- N ≤ 2×10^5

## 考え方

ステージを頂点とし、

- i → i + 1（重み A_i）
- i → X_i（重み B_i）

という辺があるグラフの、1 から N への最短距離です。**ダイクストラ法**で求めます。

X_i は i より前のこともあるので、番号順の DP では計算できません。

## 小さい例で確認

入力
```text
5
100 200 3
50 10 1
100 200 5
150 1 2
```

出力
```text
350
```

1 → 2 → 3 → 5 で 100 + 50 + 200 です。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline


def main():
    N = int(input())
    go = [()]
    for i in range(1, N):
        a, b, x = map(int, input().split())
        go.append(((i + 1, a), (x, b)))
    INF = 10**18
    dist = [INF] * (N + 1)
    dist[1] = 0
    heap = [(0, 1)]
    while heap:
        d, v = heappop(heap)
        if v == N:
            break
        if d > dist[v]:
            continue
        for u, c in go[v]:
            if d + c < dist[u]:
                dist[u] = d + c
                heappush(heap, (d + c, u))
    print(dist[N])


main()
```

計算量：O(N log N)

## 間違えやすいところ

- X_i で前のステージにもどることが、得になることもあります（後で大きくとべる場合）。

## 覚えておきたいこと

「〜すると〜へ進める」は、**グラフの最短距離**。
