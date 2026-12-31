# ABC258 F - Main Street

[問題ページ](https://atcoder.jp/contests/abc258/tasks/abc258_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大通りまでの出口を4つずつ試す**

## 問題の要約

平面の道のうち、x か y が B の倍数の線は「大通り」で、1進むのに1秒、ほかは K 秒かかります。S から G への最短の時間を求めてください（T 個）。

- T ≤ 2×10^5

## 考え方

### 進み方の種類

- 大通りを使わず、まっすぐ行く：`K × (横の差 + 縦の差)`
- S から一番近い大通りに出て、大通りを進み、G の近くで降りる

S から大通りへの出口は、上下左右の**4つ**です（囲んでいるマスの辺）。G も4つなので、16通りを全部試します。

### 大通りの2点の間

ほとんどの場合、`横の差 + 縦の差` で行けます。例外は、「2点が別々の**平行な**大通りの上にあって、同じブロックの列の中にいる」ときです。このときは、

- ブロックの上か下の大通りまで回り道する
- 回り道せず、ブロックの中を K 秒ずつで横切る

の短い方です。

S がもう大通りの上にいるときも、距離 0 の出口として同じように扱えます。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
10 5 2 3 12 3
10 100 0 5 10 5
```

出力
```text
36
20
```

2つ目は、大通りを回り道して 5 + 10 + 5 = 20 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = []

    def side(x1, y1, x2, y2, B, K):
        # (x1, y1), (x2, y2) がどちらも縦の大通りの上にあるときの時間
        dx, dy = abs(x1 - x2), abs(y1 - y2)
        if dx == 0 or y1 // B != y2 // B or y1 % B == 0 or y2 % B == 0:
            return dx + dy
        a, b = y1 % B, y2 % B
        around = min(a + b, 2 * B - a - b) + dx  # 上か下を回る
        across = K * dx + dy  # ブロックの中を横切る
        return min(around, across)

    def road(p, q, B, K):  # 大通りの上の 2 点の間
        if p[0] % B == 0 and q[0] % B == 0:
            return side(p[0], p[1], q[0], q[1], B, K)
        if p[1] % B == 0 and q[1] % B == 0:
            return side(p[1], p[0], q[1], q[0], B, K)
        return abs(p[0] - q[0]) + abs(p[1] - q[1])

    def exits(x, y, B, K):  # 大通りへの出口と、そこまでの時間
        a, b = x % B, y % B
        if a == 0 or b == 0:
            return [(x, y, 0)]
        return [(x - a, y, K * a), (x + B - a, y, K * (B - a)),
                (x, y - b, K * b), (x, y + B - b, K * (B - b))]

    for i in range(1, len(data), 6):
        B, K, sx, sy, gx, gy = data[i:i + 6]
        best = K * (abs(sx - gx) + abs(sy - gy))
        goals = exits(gx, gy, B, K)
        for p in exits(sx, sy, B, K):
            for q in goals:
                t = p[2] + q[2] + road(p, q, B, K)
                if t < best:
                    best = t
        out.append(best)
    print("\n".join(map(str, out)))


main()
```

計算量：O(16T)

## 間違えやすいところ

- 平行な大通りの間の回り道を忘れると、短すぎる答えになります。

## 覚えておきたいこと

場合分けが多い最短経路は、**通る場所の候補を少なくして、全部試す**。
