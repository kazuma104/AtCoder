# ABC130 F - Minimum Bounding Box

[問題ページ](https://atcoder.jp/contests/abc130/tasks/abc130_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：候補の時刻だけ調べる**

## 問題の要約

N 個の点が、上下左右のどれかに秒速1で動きます。好きな時刻に止めて、全部の点を囲む長方形の面積を最小にしてください。

- N ≤ 10^5

## 考え方

### 端の動き

x の最大値を考えます。

- 右に動く点の中の最大：1秒に +1
- 左に動く点の中の最大：1秒に −1
- 上下に動く点の中の最大：変わらない

だから、x の最大値は、この**3つの直線の一番大きいもの**です。N 個の点は3つの数にまとめられます。x の最小値、y の最大値・最小値も同じです。

### 最小になる時刻

幅も高さも、折れ線になります。折れ目と折れ目の間では、面積は「直線 × 直線」です。

- 両方増える・両方減るとき → 端で最小
- 片方が増え、片方が減るとき → 上に出っ張った形なので、やはり端で最小

つまり、**折れ目の時刻（と時刻 0）だけ**を調べれば十分です。折れ目は、直線同士の交点なので、最大でも12個です。

## 小さい例で確認

入力
```text
2
0 3 D
3 0 L
```

出力
```text
0
```

3秒後に、どちらの点も (0, 0) に集まります。

## コード

```python
import sys
input = sys.stdin.readline

INF = float("inf")
SPEED = {"R": (1, 0), "L": (-1, 0), "U": (0, 1), "D": (0, -1)}

# high[軸][速さ] = 最大の座標、low[軸][速さ] = 最小の座標
high = [{1: -INF, 0: -INF, -1: -INF} for _ in range(2)]
low = [{1: INF, 0: INF, -1: INF} for _ in range(2)]
for _ in range(int(input())):
    x, y, d = input().split()
    for axis, value in enumerate((int(x), int(y))):
        v = SPEED[d][axis]
        high[axis][v] = max(high[axis][v], value)
        low[axis][v] = min(low[axis][v], value)

times = {0.0}
for lines in high + low:
    for v1, v2 in ((1, 0), (1, -1), (0, -1)):
        a, b = lines[v1], lines[v2]
        if abs(a) != INF and abs(b) != INF:
            t = (b - a) / (v1 - v2)  # 2本の直線の交点
            if t > 0:
                times.add(t)


def area(t):
    result = 1
    for axis in range(2):
        top = max(value + v * t for v, value in high[axis].items())
        bottom = min(value + v * t for v, value in low[axis].items())
        result *= top - bottom
    return result


print(area(min(times, key=area)))
```

計算量：O(N)

## 間違えやすいところ

- 折れ目は 0.5 秒の所にもできます。整数の時刻だけでは足りません。

## 覚えておきたいこと

たくさんの点の最大は、**同じ動きのものをまとめる**と数本の直線になる。
