# ABC274 E - Booster

[問題ページ](https://atcoder.jp/contests/abc274/tasks/abc274_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：訪れた場所の集合と速さ**

## 問題の要約

原点から出発し、N 個の街を全部訪れて、原点にもどります。M 個の宝箱は、訪れるたびに速さが2倍になります（訪れなくてもよい）。最短の時間を求めてください。

- N ≤ 12、M ≤ 5

## 考え方

場所は全部で17個以下なので、「訪れた場所の集合」と「今いる場所」を状態にした**ビット DP**ができます。

`dp[集合][今の場所]` = その状態になる最短の時間

速さは、集合に入っている宝箱の個数 c だけで決まり、`2^c` です。だから、次の場所へは `距離 ÷ 2^c` の時間で行けます。

最後は、街が全部入っている集合について、原点にもどる時間を足し、一番小さいものを選びます。

状態は `2^17 × 17` 個、移動先は17個なので、約3800万回です。numpy で、集合の大きさが同じものをまとめて計算します。

## 小さい例で確認

入力
```text
1 1
2 0
1 0
```

出力
```text
2.5
```

宝箱まで1秒、そこから速さ2になり、街まで0.5秒、もどるのに1秒です。

## コード

```python
import numpy as np

N, M = map(int, input().split())
P = np.array([list(map(int, input().split())) for _ in range(N + M)], dtype=float)
K = N + M
start = np.hypot(P[:, 0], P[:, 1])  # 原点からの距離
D = np.hypot(P[:, None, 0] - P[:, 0], P[:, None, 1] - P[:, 1])

masks = np.arange(1 << K)
size = sum((masks >> i) & 1 for i in range(K))
boxes = sum(((masks >> i) & 1 for i in range(N, K)), masks * 0)
speed = 2.0 ** boxes

dp = np.full((1 << K, K), 1e18)
for i in range(K):
    dp[1 << i, i] = start[i]
for c in range(1, K):
    m = masks[size == c]
    # best[集合][次の場所]
    best = (dp[m][:, :, None] + D[None] / speed[m][:, None, None]).min(axis=1)
    for j in range(K):
        ok = (m >> j) & 1 == 0
        dp[m[ok] | 1 << j, j] = best[ok, j]
towns = (1 << N) - 1
m = masks[(masks & towns) == towns]
print(float((dp[m] + start / speed[m][:, None]).min()))
```

計算量：O(2^(N+M) × (N+M)²)

## 間違えやすいところ

- 宝箱は全部訪れる必要はありません。街だけが全部入っていればよいです。

## 覚えておきたいこと

場所が20個以下で「全部訪れる」なら、**集合を状態にするビット DP**。
