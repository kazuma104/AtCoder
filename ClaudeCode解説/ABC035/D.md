# ABC035 D - トレジャーハント

[問題ページ](https://atcoder.jp/contests/abc035/tasks/abc035_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ダイクストラ法を2回**

## 問題の要約

町 1 から出発し、T 分後に町 1 へ戻ります。町 i に1分いるごとに A_i 円もらえます。一方通行の道があり、移動には時間がかかります。最大でいくらもらえますか。

- N, M ≤ 10^5

## 考え方

### 滞在する町は1つだけでよい

いくつかの町に滞在するより、通る町の中で**一番 A が大きい町にまとめて滞在**する方が、同じ時間で多くもらえます。だから、滞在する町 i を1つ決めて考えます。

```
もらえる額 = (T − 1からiへの最短 − iから1への最短) × A_i
```

### 2種類の最短距離

- 1 から各町へ：普通にダイクストラ法
- 各町から 1 へ：町ごとに計算すると大変です。そこで、**道の向きを全部逆にした**グラフで、1 からダイクストラ法を行います。逆向きに 1 → i と進むことは、元の向きで i → 1 と進むことと同じです。

## 小さい例で確認

入力
```text
2 2 10
1 5
1 2 3
2 1 2
```

出力
```text
25
```

町1にずっといると 10円です。町2へ行くと、往復に5分かかり、残りの5分で 25円もらえます。

## コード

```python
import sys
import heapq
input = sys.stdin.readline

N, M, T = map(int, input().split())
A = list(map(int, input().split()))
forward = [[] for _ in range(N)]
backward = [[] for _ in range(N)]  # 向きを逆にした道
for _ in range(M):
    a, b, c = map(int, input().split())
    forward[a - 1].append((b - 1, c))
    backward[b - 1].append((a - 1, c))


def dijkstra(graph):
    dist = [float("inf")] * N
    dist[0] = 0
    heap = [(0, 0)]
    while heap:
        d, v = heapq.heappop(heap)
        if d > dist[v]:
            continue
        for u, c in graph[v]:
            if d + c < dist[u]:
                dist[u] = d + c
                heapq.heappush(heap, (d + c, u))
    return dist


go = dijkstra(forward)
back = dijkstra(backward)
ans = 0
for i in range(N):
    stay = T - go[i] - back[i]  # 滞在できる時間
    if stay > 0:
        ans = max(ans, stay * A[i])
print(ans)
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 一方通行なので、行きと帰りの時間は違います。
- 往復だけで T 分を超える町や、着けない町は除きます。

## 覚えておきたいこと

「全部の点から1点への最短」は、**辺を逆向きにして1回**のダイクストラ法。
