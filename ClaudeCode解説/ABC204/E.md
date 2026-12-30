# ABC204 E - Rush Hour 2

[問題ページ](https://atcoder.jp/contests/abc204/tasks/abc204_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：待つなら√Dあたりまで**

## 問題の要約

道路 i を時刻 t に通り始めると、`C_i + D_i ÷ (t+1)`（切り捨て）の時間がかかります。町で待つこともできます。町 1 から町 N に着く最も早い時刻を求めてください（無理なら −1）。

- N, M ≤ 10^5

## 考え方

早く着いても待てばよいので、**ダイクストラ法**が使えます。問題は、「時刻 now に町にいるとき、いつ出発すると一番早く着くか」です。

到着の時刻は `t + C + D ÷ (t+1)` です。`t + D ÷ (t+1)` は、`t + 1 = √D` のあたりで一番小さくなります。

- now が √D より後 → 待つほど遅くなるので、すぐ出発する
- now が √D より前 → √D のあたりまで待って出発する

切り捨てがあるので、√D の前後のいくつかの時刻を全部試して、一番早いものを選びます。

## 小さい例で確認

入力
```text
2 1
1 2 3 9
```

出力
```text
8
```

すぐ出発すると 0+3+9 = 12 ですが、時刻2まで待つと 2+3+9÷3 = 8 に着きます。

## コード

```python
import sys
from heapq import heappush, heappop
from math import isqrt
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b, c, d = map(int, input().split())
    best = isqrt(d)  # 出発に一番よい時刻の目安
    graph[a].append((b, c, d, best))
    graph[b].append((a, c, d, best))

INF = 10**18
dist = [INF] * (N + 1)
dist[1] = 0
heap = [(0, 1)]
while heap:
    now, v = heappop(heap)
    if now > dist[v]:
        continue
    for to, c, d, best in graph[v]:
        arrive = now + c + d // (now + 1)
        for t in range(max(now, best - 3), best + 3):
            arrive = min(arrive, t + c + d // (t + 1))
        if arrive < dist[to]:
            dist[to] = arrive
            heappush(heap, (arrive, to))
print(dist[N] if dist[N] < INF else -1)
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 時刻は整数なので、√D ちょうどではなく、前後も調べます。

## 覚えておきたいこと

`t + D/t` は、**t = √D** のあたりで最小になる。
