# ABC342 E - Last Train

[問題ページ](https://atcoder.jp/contests/abc342/tasks/abc342_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：終点から逆向きに、遅く出発できる順に**

## 問題の要約

駅と電車の情報があります。電車は、時刻 `l, l + d, …, l + (k−1)d` に駅 A を出て、c だけ後に駅 B に着きます。それぞれの駅について、駅 N に着ける一番遅い出発の時刻を求めてください。

- N, M ≤ 2×10^5

## 考え方

終点 N から**逆向き**に考えます。`f(v)` = 駅 v にこの時刻までにいれば N に着ける、という最も遅い時刻とします。f(N) = ∞ です。

電車 (l, d, k, c, A, B) に乗ると、B に着く時刻が f(B) 以下であればよいです。出発の時刻 t は、`t + c ≤ f(B)` となる中で一番遅いもので、

```
t = l + min(k − 1, (f(B) − c − l) // d) × d    （f(B) − c ≥ l のとき）
```

です。

出発は到着より前なので、f(A) の候補は f(B) より小さくなります。だから、**ダイクストラ法**と同じように、f の大きい駅から順に決めていけばよいです。

## 小さい例で確認

入力
```text
6 7
10 5 10 3 1 3
13 5 10 2 3 4
15 5 10 7 4 6
3 10 2 4 2 5
7 10 2 3 5 6
5 3 18 2 2 3
6 3 20 4 2 1
```

出力
```text
55
56
58
60
17
```

公式の例と同じです。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    trains = [[] for _ in range(N + 1)]  # 着く駅ごと
    for i in range(2, 2 + 6 * M, 6):
        l, d, k, c, a, b = data[i:i + 6]
        trains[b].append((l, d, k, c, a))
    f = [-1] * (N + 1)
    f[N] = 1 << 62
    heap = [(-f[N], N)]
    while heap:
        t, v = heappop(heap)
        t = -t
        if t < f[v]:
            continue
        for l, d, k, c, a in trains[v]:
            rest = t - c - l
            if rest >= 0:
                s = l + min(k - 1, rest // d) * d
                if s > f[a]:
                    f[a] = s
                    heappush(heap, (-s, a))
    for v in range(1, N):
        print(f[v] if f[v] >= 0 else "Unreachable")


main()
```

計算量：O(M log M)

## 間違えやすいところ

- 出発の回数は k 回だけです。`k − 1` をこえないようにします。

## 覚えておきたいこと

「一番遅い出発」は、**終点から逆向き**のダイクストラ法。
