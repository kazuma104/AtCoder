# ABC202 F - Integer Convex Hull

[問題ページ](https://atcoder.jp/contests/abc202/tasks/abc202_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：凸多角形を角度順に作る**

## 問題の要約

N 個の点（どの3点も一直線上にない）から3個以上選びます。凸包の面積が整数になる選び方は何通りありますか（mod 10^9+7）。

- N ≤ 80

## 考え方

### 何を数えるか

凸包（輪ゴムで囲んだ形）の頂点を決めると、内側の点は選んでも選ばなくてもよいので、内側に c 個あれば `2^c` 通りです。

つまり、全部の凸多角形について、面積が整数なら `2^(内側の点の数)` を足します。

### 三角形に分ける

一番下の頂点 p を決めると、多角形は `p, a, b` という三角形に分けられます（a → b は多角形の辺）。面積の偶奇も、内側の点の数も、三角形ごとの合計になります。

面積の2倍は整数なので、「2倍の面積が偶数か」だけを覚えます。

### 角度の順

反時計回りの凸多角形では、辺の向きの角度がだんだん大きくなります。そこで、全部の辺 (a → b) を**角度の順**に並べておき、その順に DP を更新すれば、必ず凸多角形になります。

`dp[今の頂点][面積の偶奇]` = 重みの合計

### 三角形の内側の点の数

「直線 a → b の左側にある点の集合」をビットで持っておきます。3辺の左側の集合の共通部分（AND）が、三角形の内側の点です。

p → a → p のように往復しただけの「2角形」も数えてしまうので、最後にその分（`N(N−1)/2`）を引きます。

## 小さい例で確認

入力
```text
3
0 0
2 0
0 1
```

出力
```text
1
```

面積はちょうど1です。

## コード

```python
from math import atan2, pi

N = int(input())
P = sorted(tuple(map(int, input().split()))[::-1] for _ in range(N))
P = [(x, y) for y, x in P]  # 下にある順
MOD = 10**9 + 7


def area2(a, b, c):
    # 三角形の面積の2倍（反時計回りならプラス）
    ax, ay = P[a]
    bx, by = P[b]
    cx, cy = P[c]
    return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)


left = [[0] * N for _ in range(N)]  # 直線 a → b の左側の点の集合
edges = []
for a in range(N):
    for b in range(N):
        if a == b:
            continue
        for c in range(N):
            if area2(a, b, c) > 0:
                left[a][b] |= 1 << c
        angle = atan2(P[b][1] - P[a][1], P[b][0] - P[a][0])
        if angle < 0:
            angle += 2 * pi
        edges.append((angle, a, b))
edges.sort()

ans = 0
for p in range(N):  # 一番下の頂点
    dp = [[0, 0] for _ in range(N)]
    for _, a, b in edges:
        if a < p or b < p:
            continue
        if a == p:  # 最初の辺
            dp[b][0] += 1
        elif b == p:  # 最後の辺
            ans += dp[a][0]
        elif left[p][a] >> b & 1:
            inside = left[p][a] & left[a][b] & left[b][p]
            weight = pow(2, bin(inside).count("1"), MOD)
            odd = area2(p, a, b) % 2
            dp[b][odd] += dp[a][0] * weight % MOD
            dp[b][1 - odd] += dp[a][1] * weight % MOD
print((ans - N * (N - 1) // 2) % MOD)
```

計算量：O(N³)

## 間違えやすいところ

- 同じ多角形を何度も数えないように、一番下の頂点を決めます。

## 覚えておきたいこと

凸多角形の数え上げは、**辺を角度順に並べた DP**。
