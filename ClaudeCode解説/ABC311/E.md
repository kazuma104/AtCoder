# ABC311 E - Defect-free Squares

[問題ページ](https://atcoder.jp/contests/abc311/tasks/abc311_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：右下の角ごとに、一番大きい正方形を求める**

## 問題の要約

H×W のマスに、穴の空いたマスが N 個あります。穴を含まない正方形の領域はいくつありますか。

- H, W ≤ 3000、N ≤ 10^5

## 考え方

マス (i, j) を**右下の角**とする正方形のうち、穴のない一番大きいものの大きさを `d[i][j]` とします。それより小さいものも全部穴がないので、(i, j) を右下の角とするものは `d[i][j]` 個です。答えは、d の合計です。

```
穴なら 0、そうでなければ
d[i][j] = min( d[i−1][j], d[i][j−1], d[i−1][j−1] ) + 1
```

### 速く計算する

900万マスあるので、numpy を使います。`i + j` が同じマス（ななめの列）同士は、おたがいに関係しないので、**ななめの列ごと**にまとめて計算できます。

`i + j = s` の列の値は、1つ前の列（s − 1）と2つ前の列（s − 2）から求まります。

## 小さい例で確認

入力
```text
2 3 1
2 3
```

出力
```text
6
```

1×1 が5個、2×2 が1個です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
H, W = data[:2].tolist()
a, b = data[3::2], data[4::2]
hole = np.zeros((H + 1, W + 1), dtype=bool)
hole[a, b] = True
flat = hole.ravel()
# before1[i], before2[i] = i 行目の、1 つ前・2 つ前のななめの列の値
before1 = np.zeros(H + 1, dtype=np.int64)
before2 = np.zeros(H + 1, dtype=np.int64)
ans = 0
for s in range(2, H + W + 1):  # i + j = s
    low, high = max(1, s - W), min(H, s - 1)
    now = np.zeros(H + 1, dtype=np.int64)
    d = np.minimum(before1[low - 1:high], before1[low:high + 1])  # 上と左
    d = np.minimum(d, before2[low - 1:high]) + 1  # 左上
    first = low * (W + 1) + s - low
    holes = flat[first:first + W * (high - low) + 1:W]
    d[holes] = 0
    now[low:high + 1] = d
    ans += int(d.sum())
    before1, before2 = now, before1
print(ans)
```

計算量：O(HW)

## 間違えやすいところ

- 普通の Python の二重ループでは、900万回の計算に時間がかかります。

## 覚えておきたいこと

正方形の数は、**右下の角ごとの最大の大きさ**を足せばよい。
