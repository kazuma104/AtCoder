# ABC228 F - Stamp Game

[問題ページ](https://atcoder.jp/contests/abc228/tasks/abc228_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2次元の累積和と窓の最大値**

## 問題の要約

H×W のマス目に数が書かれています。先手が h1×w1 の黒いスタンプ、後手が h2×w2 の白いスタンプを押します。黒いマスの数の合計を、先手は最大に、後手は最小にします。結果を求めてください。

- H, W ≤ 1000

## 考え方

後手は、黒い長方形と重なる部分の合計が一番大きくなるように押します。白が黒より大きい向きは、黒の大きさに切り詰めて `h2 = min(h1, h2)`、`w2 = min(w1, w2)` とすれば、**黒の中に完全に入れる**と考えて大丈夫です。

先手が左上を (i, j) に決めたときの結果は、

```
(黒の合計) − (黒の中に入る、h2×w2 の長方形の合計の最大)
```

### 計算

1. **2次元累積和**で、h1×w1 と h2×w2 の長方形の合計を、全部の場所について求める
2. h2×w2 の合計の表で、「(h1−h2+1) × (w1−w2+1) の窓の中の最大」を求める

窓の最大は、縦と横を別々に計算できます。長さ 1, 2, 4, … の窓の最大を、2倍ずつ広げて作ると、numpy で簡単に計算できます。

## 小さい例で確認

入力
```text
2 2 2 1 1 1
3 1
2 4
```

出力
```text
2
```

左の列（3と2）なら 2 が残り、右の列（1と4）なら 1 が残ります。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
H, W, h1, w1, h2, w2 = data[:6].tolist()
A = data[6:].reshape(H, W)
h2 = min(h1, h2)
w2 = min(w1, w2)

total = np.zeros((H + 1, W + 1), dtype=np.int64)
total[1:, 1:] = A.cumsum(axis=0).cumsum(axis=1)


def sums(h, w):  # h×w の長方形の合計の表
    return total[h:, w:] - total[:-h, w:] - total[h:, :-w] + total[:-h, :-w]


def window_max(a, length):  # 縦に length 個の中の最大
    now = 1
    while now < length:
        step = min(now, length - now)
        a = np.maximum(a[:-step], a[step:])
        now += step
    return a


black = sums(h1, w1)
white = sums(h2, w2)
white = window_max(white, h1 - h2 + 1)
white = window_max(white.T, w1 - w2 + 1).T
print(int((black - white).max()))
```

計算量：O(HW log(HW))

## 間違えやすいところ

- 後手の長方形が黒からはみ出しても得はしないので、中に入れる場合だけで十分です。

## 覚えておきたいこと

長方形の合計は**2次元累積和**、窓の最大は**縦と横に分けて**計算する。
