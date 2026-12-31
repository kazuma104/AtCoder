# ABC356 G - Freestyle

[問題ページ](https://atcoder.jp/contests/abc356/tasks/abc356_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：泳ぎ方を平面の点と見て、凸包との交点を求める**

## 問題の要約

N 種類の泳ぎ方があり、1秒あたり体力を A_i 使って B_i m 進みます。体力 C 以下で D m 進むための、最小の秒数を Q 回答えてください（できなければ −1）。

- N, Q ≤ 2×10^5

## 考え方

### 平均を考える

T 秒間、いくつかの泳ぎ方を組み合わせると、1秒あたりの平均 (a, b) は、点 (A_i, B_i) の**凸包**（全部の点をかこむ形）の中のどこかになります。

必要なのは、`a × T ≤ C` と `b × T ≥ D` です。T を小さくするには、点 `(C/T, D/T)` が、原点から遠いほどよいです。つまり、**原点から (C, D) の向きにのびる直線**が、凸包の上側の線をどこで通りぬけるかを求める問題です。

### 必要な点

凸包の上側のうち、`B/A` が最大の点から、B が最大の点までだけを使います。この間では、A も B も増え、`B/A` は減っていきます。

- `D/C` が、最大の `B/A` より大きい：できないので −1
- `D/C` が、B が最大の点の `B/A` 以下：一番速い泳ぎ方だけで泳げばよく、`T = D ÷ （B の最大）`
- それ以外：`B/A` の順に二分探索して、`D/C` をはさむ隣同士の2点 (A_1, B_1), (A_2, B_2) を見つける。`A_1 t_1 + A_2 t_2 = C`、`B_1 t_1 + B_2 t_2 = D` を解いて、`T = t_1 + t_2`

比べるのは整数の掛け算で行い、最後に1回だけ割り算をします。

## 小さい例で確認

入力
```text
3
1 2
2 3
3 4
1
6 9
```

出力
```text
3.000000000000000
```

2 番目の泳ぎ方で3秒です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    points = sorted(zip(data[1:1 + 2 * N:2], data[2:2 + 2 * N:2]))
    hull = []  # 上側の凸包
    for a, b in points:
        if hull and hull[-1][1] >= b:  # 体力を多く使うのに、速くない
            continue
        if hull and hull[-1][0] == a:
            hull.pop()
        while len(hull) >= 2:
            (a1, b1), (a2, b2) = hull[-2], hull[-1]
            if (b2 - b1) * (a - a2) <= (b - b2) * (a2 - a1):
                hull.pop()
            else:
                break
        hull.append((a, b))
    # B/A が最大の点より左を取り除く
    s = 0
    while s + 1 < len(hull) and hull[s + 1][1] * hull[s][0] >= hull[s][1] * hull[s + 1][0]:
        s += 1
    hull = hull[s:]
    Q = data[1 + 2 * N]
    out = []
    for q in range(2 + 2 * N, 2 + 2 * N + 2 * Q, 2):
        C, D = data[q], data[q + 1]
        a, b = hull[0]
        if b * C < D * a:
            out.append("-1")
            continue
        low, high = 0, len(hull)  # low 番目は B/A >= D/C
        while high - low > 1:
            m = (low + high) // 2
            a, b = hull[m]
            if b * C >= D * a:
                low = m
            else:
                high = m
        a1, b1 = hull[low]
        if high == len(hull):
            T = D / b1
        else:
            a2, b2 = hull[high]
            T = (C * (b2 - b1) - D * (a2 - a1)) / (a1 * b2 - a2 * b1)
        out.append(f"{T:.15f}")
    print("\n".join(out))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 一番速い泳ぎ方だけで体力が足りるときは、体力が余ってもかまいません。

## 覚えておきたいこと

「割合を自由に混ぜる」問題は、**点の凸包**と、原点からの直線で考える。
