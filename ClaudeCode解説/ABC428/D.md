# ABC428 D - 183184

[問題ページ](https://atcoder.jp/contests/abc428/tasks/abc428_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：桁数ごとに、平方数の個数を平方根で数える**

## 問題の要約

`f(x, y)` = x と y の 10 進法の表記をつなげた数、とします。1 ≤ x ≤ D で、`f(C, C + x)` が平方数になる x の個数を求めてください（テストケースは T 個）。

- T ≤ 3×10^5、C ≤ 2×10^8、D ≤ 5×10^9

## 考え方

y = C + x とすると、y は `C + 1 〜 C + D` を動きます。y の桁数 d を決めると、つなげた数は

```
C × 10^d + y
```

なので、y が動く範囲では、続いた整数の範囲になります。

範囲 `[l, r]` の中の平方数の個数は、`⌊√r⌋ − ⌊√(l − 1)⌋` です。

桁数は 1〜10 の 10 通りだけなので、それぞれで計算して足します。数は `2×10^18` 以下で、64 ビットの整数に収まります。テストケースが多いので、numpy でまとめて計算します。小数の平方根は誤差が出るので、整数で確かめて直します。

## 小さい例で確認

入力
```text
2
4 80
183 5000
```

出力
```text
3
2
```

1つ目は 49, 441, 484、2つ目は 183184 = 428² と 1833316 = 1354² です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
C, D = data[1::2], data[2::2]


def root(x):  # 平方根の切り捨て
    r = np.sqrt(x.astype(np.float64)).astype(np.int64)
    r -= r * r > x
    r += (r + 1) * (r + 1) <= x
    return r


ans = np.zeros(len(C), dtype=np.int64)
for d in range(1, 11):
    l = np.maximum(C + 1, 10 ** (d - 1))
    r = np.minimum(C + D, 10**d - 1)
    ok = np.flatnonzero(l <= r)
    base = C[ok] * 10**d
    ans[ok] += root(base + r[ok]) - root(base + l[ok] - 1)
print("\n".join(map(str, ans.tolist())))
```

計算量：O(10 T)

## 間違えやすいところ

- 桁数が変わると、つなげた数は飛びます。1つの範囲として計算できません。

## 覚えておきたいこと

数字をつなげる問題は、**桁数で分ける**と、続いた整数の範囲になる。
