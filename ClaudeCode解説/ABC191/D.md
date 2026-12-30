# ABC191 D - Circle Lattice Points

[問題ページ](https://atcoder.jp/contests/abc191/tasks/abc191_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：整数に直して数える**

## 問題の要約

中心 (X, Y)、半径 R の円の中（周の上も含む）にある、座標が整数の点の数を求めてください。値は小数第4位まであります。

- |X|, |Y|, R ≤ 10^5

## 考え方

小数のまま計算すると、ちょうど円の周にある点で誤差が出ます。そこで、**全部を 10000 倍して整数**にします。

x 座標を1つ決めると、円の中の y の範囲は、中心から上下に `√(R² − (x − X)²)` までです。

- `isqrt`（切り捨ての整数の平方根）を使えば、誤差なしで計算できる
- その範囲にある 10000 の倍数の個数を数える

x は最大で20万通りほどなので間に合います。

## 小さい例で確認

入力
```text
0.5 0.5 1
```

出力
```text
4
```

(0,0), (0,1), (1,0), (1,1) の4個です。

## コード

```python
from math import isqrt

BASE = 10000
X, Y, R = (round(float(s) * BASE) for s in input().split())

count = 0
# 範囲の中の x（整数）を順に見る。切り上げは -(-a // b)
for x in range(-(-(X - R) // BASE), (X + R) // BASE + 1):
    half = isqrt(R * R - (x * BASE - X)**2)
    top = (Y + half) // BASE
    bottom = -(-(Y - half) // BASE)
    count += top - bottom + 1
print(count)
```

計算量：O(R)

## 間違えやすいところ

- 小数を整数に直すとき、`int` だと切り捨てられて1ずれることがあります。`round` を使います。

## 覚えておきたいこと

小数の桁数が決まっているなら、**何倍かして整数**で計算する。
