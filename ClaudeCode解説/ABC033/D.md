# ABC033 D - 三角形の分類

[問題ページ](https://atcoder.jp/contests/abc033/tasks/abc033_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：角度のソート**

## 問題の要約

平面上に N 個の点があり、どの3点も一直線上にありません。3点で作る三角形のうち、鋭角・直角・鈍角三角形の個数をそれぞれ求めてください。

- N ≤ 2000

## 考え方

### 三角形ではなく、角を数える

三角形は約13億個あるので、全部は調べられません。そこで次の事実を使います。

- 直角三角形には、90°の角が**ちょうど1つ**
- 鈍角三角形には、90°より大きい角が**ちょうど1つ**

だから、全部の角の中で「90°の角の個数」と「90°より大きい角の個数」を数えれば、それが三角形の個数です。鋭角三角形は、全体から引けば求まります。

### 角の数え方

1つの点 P を角の頂点とします。

1. P から見たほかの点の**方向（角度）**を全部求めて、小さい順に並べる
2. それぞれの方向 a について、`a + 90°` ちょうどの個数と、`a + 90°` から `a + 180°` までの個数を、二分探索で数える

一回りして戻る分のために、360°足したものも後ろにつなげておきます。点ごとに並べ替えるだけなので、N² log N で済みます。

## 小さい例で確認

入力
```text
4
0 0
2 0
0 2
3 3
```

出力
```text
1 1 2
```

(0,0), (2,0), (0,2) が直角三角形、(2,0), (0,2), (3,3) が鋭角三角形です。残りの2つは、(2,0) か (0,2) の角が90°より大きく、鈍角三角形です。

## コード

```python
import sys
import numpy as np
from math import pi

data = np.array(sys.stdin.read().split(), dtype=np.int64)
N = int(data[0])
x = data[1::2].astype(np.float64)
y = data[2::2].astype(np.float64)

EPS = 1e-11  # 角度の計算誤差の分の余裕
right = 0
obtuse = 0
for i in range(N):
    angle = np.arctan2(np.delete(y, i) - y[i], np.delete(x, i) - x[i])
    angle.sort()
    twice = np.concatenate([angle, angle + 2 * pi])
    a = np.searchsorted(twice, angle + pi / 2 - EPS)
    b = np.searchsorted(twice, angle + pi / 2 + EPS)
    c = np.searchsorted(twice, angle + pi)
    right += int((b - a).sum())  # ちょうど 90°
    obtuse += int((c - b).sum())  # 90° より大きく 180° より小さい

total = N * (N - 1) * (N - 2) // 6
print(total - right - obtuse, right, obtuse)
```

計算量：O(N² log N)

## 間違えやすいところ

- 小数の計算には誤差があるので、ちょうど90°の判定には幅を持たせます。ただし大きすぎると、90°に近い別の角まで含めてしまいます。
- 鋭角は1つの三角形に2つか3つあるので、直接は数えられません。

## 覚えておきたいこと

図形の数え上げは、**1つの図形に1つだけある特徴**を数える。
