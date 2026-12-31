# ABC366 E - Manhattan Multifocal Ellipse

[問題ページ](https://atcoder.jp/contests/abc366/tasks/abc366_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：縦と横に分けて、合わせて D 以下を数える**

## 問題の要約

N 個の点からのマンハッタン距離の合計が D 以下になる、整数の点 (x, y) は何個ありますか。

- N ≤ 2×10^5、D ≤ 10^6、座標は −10^6〜10^6

## 考え方

### 縦と横に分ける

距離の合計は、`f(x) + g(y)` と分けられます。

- `f(x) = Σ |x − x_i|`
- `g(y) = Σ |y − y_i|`

x と y は別々に決められるので、f(x) と g(y) の値を全部求めて、合計が D 以下の組を数えます。

### f の計算

`f(x) ≤ D ≤ 10^6` となる x は、どの点からも 10^6 以内なので、−2×10^6 〜 2×10^6 だけ調べます。

x を1増やすと、f は `（x 以下の点の個数） − （x より大きい点の個数）` だけ増えます。累積和で、全部の f が求まります。

### 組を数える

D 以下の値だけを取り出し、g を小さい順に並べ、f の値ごとに `D − f` 以下の g の個数を二分探索で数えます。

## 小さい例で確認

入力
```text
2 3
0 0
1 0
```

出力
```text
8
```

公式の例と同じです。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, D = int(data[0]), int(data[1])
TOP = 2 * 10**6


def distances(X):  # D 以下の、距離の合計の値
    count = np.bincount(X + TOP, minlength=2 * TOP + 1)
    left = np.cumsum(count)  # x 以下の点の個数
    f = np.empty(2 * TOP + 1, dtype=np.int64)
    f[0] = (X + TOP).sum()
    f[1:] = f[0] + np.cumsum(2 * left[:-1] - N)
    return np.sort(f[f <= D])


f = distances(data[2::2])
g = distances(data[3::2])
print(int(np.searchsorted(g, D - f, side="right").sum()))
```

計算量：O(座標の範囲 + log)

## 間違えやすいところ

- (x, y) は、与えられた点の範囲の外でもかまいません。

## 覚えておきたいこと

マンハッタン距離は、**縦と横に分けて**別々に計算できる。
