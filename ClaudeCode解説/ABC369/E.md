# ABC369 E - Sightseeing Tour

[問題ページ](https://atcoder.jp/contests/abc369/tasks/abc369_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：通る橋の順番と向きを、ビット DP で決める**

## 問題の要約

N 個の島と M 本の橋（渡る時間つき）があります。質問ごとに、指定された K 本（5本以下）の橋を全部渡って、島 1 から島 N へ行く最短の時間を答えてください。

- N ≤ 400、M ≤ 2×10^5、質問は 3000 個以下

## 考え方

### 準備

全部の島の組の最短距離を、**ワーシャル・フロイド法**で求めます（400³ = 6400万。numpy を使う）。

### 質問ごと

指定された橋を渡る順番と、それぞれの向きを決めます。橋と橋の間は、最短距離で移動します。

全部試すと `5! × 2^5` = 3840 通りで、3000 個の質問には少し多いので、**ビット DP** にします。

`best[渡った橋の集合][最後にいる島]`（最後の島は、指定された橋の両はしのどちらか）

次に渡る橋 (u, v, t) を選び、今いる場所から u へ行って v に出るか、v へ行って u に出るかを計算します。

最後に、島 N までの距離を足した最小が答えです。

## 小さい例で確認

入力
```text
3 5
1 2 10
1 3 20
1 3 30
2 3 15
2 3 25
2
1 1
2 3 5
```

出力
```text
25
70
```

公式の例と同じです。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    bridges = [(data[i] - 1, data[i + 1] - 1, data[i + 2]) for i in range(2, 2 + 3 * M, 3)]
    INF = 1 << 50
    dist = np.full((N, N), INF, dtype=np.int64)
    dist[np.arange(N), np.arange(N)] = 0
    for u, v, t in bridges:
        if t < dist[u, v]:
            dist[u, v] = dist[v, u] = t
    for k in range(N):
        np.minimum(dist, dist[:, k:k + 1] + dist[k:k + 1], out=dist)
    D = dist.tolist()
    p = 2 + 3 * M
    Q = data[p]
    p += 1
    out = []
    for _ in range(Q):
        K = data[p]
        chosen = [bridges[b - 1] for b in data[p + 1:p + 1 + K]]
        p += 1 + K
        best = [{} for _ in range(1 << K)]  # 集合 -> {今いる島: 時間}
        best[0][0] = 0
        for S in range((1 << K) - 1):
            now = best[S].items()
            for i, (u, v, t) in enumerate(chosen):
                if S >> i & 1:
                    continue
                to_u = min(d + D[x][u] for x, d in now) + t  # u から渡って v に出る
                to_v = min(d + D[x][v] for x, d in now) + t
                after = best[S | 1 << i]
                if to_u < after.get(v, INF):
                    after[v] = to_u
                if to_v < after.get(u, INF):
                    after[u] = to_v
        out.append(min(d + D[x][N - 1] for x, d in best[-1].items()))
    print("\n".join(map(str, out)))


main()
```

計算量：O(N³ + M + Q × 2^K K²)

## 間違えやすいところ

- 同じ2つの島をつなぐ橋が何本もあります。最短距離には、一番短いものだけを使います。

## 覚えておきたいこと

通るべき場所が少ないときは、**全部の最短距離 + 順番のビット DP**。
