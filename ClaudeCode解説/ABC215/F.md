# ABC215 F - Dist Max 2

[問題ページ](https://atcoder.jp/contests/abc215/tasks/abc215_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二分探索と、前にある点の最大・最小**

## 問題の要約

平面の2点の距離を「x の差と y の差の小さい方」とします。2点の距離の最大値を求めてください。

- N ≤ 2×10^5

## 考え方

「距離が d 以上の2点があるか」を考えて、d を**二分探索**します。

距離が d 以上 ⇔ x の差も y の差も **d 以上**

点を x の順に並べます。点 i の相手として、「x が `x_i − d` 以下の点」を考えます。これは並べた列の先頭から何個か（続いた範囲）です。その中に、y の差が d 以上の点があるかどうかは、**y の最大と最小**だけを見れば分かります。

先頭からの y の最大・最小は、最初に1回計算しておけばよいです。numpy でまとめて計算します。

## 小さい例で確認

入力
```text
3
0 3
3 1
4 10
```

出力
```text
4
```

(0,3) と (4,10) は、差が 4 と 7 なので距離は 4 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)[1:].reshape(-1, 2)
data = data[np.argsort(data[:, 0])]
x, y = data[:, 0], data[:, 1]
high = np.maximum.accumulate(y)  # 先頭からの y の最大
low = np.minimum.accumulate(y)

ok, ng = 0, 10**9 + 1
while ng - ok > 1:
    d = (ok + ng) // 2
    count = np.searchsorted(x, x - d, side="right")  # 相手になれる点の数
    has = count > 0
    last = count[has] - 1
    if ((high[last] - y[has] >= d) | (y[has] - low[last] >= d)).any():
        ok = d
    else:
        ng = d
print(ok)
```

計算量：O(N log N log(座標))

## 間違えやすいところ

- 全部の組を調べると、約200億回になります。

## 覚えておきたいこと

「最小の最大化」は**二分探索**。条件は「両方とも d 以上」に変わる。
