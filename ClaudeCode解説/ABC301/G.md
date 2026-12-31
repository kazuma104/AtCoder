# ABC301 G - Worst Picture

[問題ページ](https://atcoder.jp/contests/abc301/tasks/abc301_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2本の直線の交点から撮る**

## 問題の要約

3次元の空間に N 人（x > 0）がいます。x < 0 の点 p から写真を撮ると、p から見て誰かのちょうど後ろにいる人は写りません。写る人数の最小値を求めてください。

- N ≤ 50

## 考え方

同じ直線上に k 人が並ぶとき、その直線上に p を置くと `k − 1` 人が隠れます。だから、p は、できるだけ多くの「2人以上を通る直線」の交点に置きたいです。

### 直線を全部作る

2人を選んでできる直線は、多くても1225本です。x が同じ2人の直線は、x < 0 の所を通らないので使いません。同じ直線は、「乗っている人の集合」でまとめます。

### 直線ごとに調べる

p を直線 i の上に置くと決めます。ほかの直線 j との交点を求め、**同じ交点になる直線**の `（人数 − 1）` を合計します。その最大に、直線 i の `（人数 − 1）` を足したものが、隠れる人数です。

### 交点を正確に求める

`直線 i : a + t d`、`直線 j : b + s e` とします。外積 `c = d × e` を使うと、

- 平行でない：c ≠ 0
- 同じ平面にある（交わる）：`(b − a) · c = 0`
- 交点：`t = ((b − a) × e) · c ÷ (c · c)`

です。t を約分した分数で表せば、誤差なしでくらべられます。計算の途中も64ビットの整数に収まります。

## 小さい例で確認

入力
```text
3
1 1 1
2 2 2
100 99 100
```

出力
```text
2
```

(1,1,1) と (2,2,2) の直線上から撮ると、1人隠れます。

## コード

```python
import numpy as np


def main():
    N = int(input())
    P = [tuple(map(int, input().split())) for _ in range(N)]

    def on_line(a, d, p):
        v = [p[k] - a[k] for k in range(3)]
        return v[0] * d[1] == v[1] * d[0] and v[0] * d[2] == v[2] * d[0] and v[1] * d[2] == v[2] * d[1]

    lines = {}
    for i in range(N):
        for j in range(i):
            if P[i][0] != P[j][0]:
                d = [P[i][k] - P[j][k] for k in range(3)]
                members = tuple(k for k in range(N) if on_line(P[j], d, P[k]))
                lines[members] = (P[j], d)
    if not lines:
        print(N)
        return
    A = np.array([a for a, d in lines.values()], dtype=np.int64)
    D = np.array([d for a, d in lines.values()], dtype=np.int64)
    hidden = np.array([len(m) - 1 for m in lines], dtype=np.int64)
    best = int(hidden.max())
    for i in range(len(A)):
        c = np.cross(D[i], D)
        gap = A - A[i]
        ok = c.any(axis=1) & ((gap * c).sum(axis=1) == 0)
        c = c[ok]
        num = (np.cross(gap[ok], D[ok]) * c).sum(axis=1)
        den = (c * c).sum(axis=1)
        behind = A[i, 0] * den + num * D[i, 0] < 0  # 交点の x がマイナス
        g = np.gcd(num, den)
        total = {}
        keys = zip((num // g)[behind].tolist(), (den // g)[behind].tolist())
        for key, h in zip(keys, hidden[ok][behind].tolist()):
            total[key] = total.get(key, 0) + h
        if total:
            best = max(best, int(hidden[i]) + max(total.values()))
    print(N - best)


main()
```

計算量：O(N⁴)（直線の組の数）

## 間違えやすいところ

- 小数で交点を求めると、同じ交点かどうかを間違えることがあります。

## 覚えておきたいこと

「一番良い点」は、**直線の交点**だけを調べれば見つかる。
