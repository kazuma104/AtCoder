# ABC213 A - Bitwise Exclusive Or

[問題ページ](https://atcoder.jp/contests/abc213/tasks/abc213_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：もう一度 xor する**

## 問題の要約

`A xor C = B` となる C を求めてください。

## 考え方

xor は、同じ数を 2 回行うともとにもどります。両辺に A を xor すると、

```
C = A xor B
```

Python では `^` で計算します。

## 小さい例で確認

入力
```text
3 6
```

出力
```text
5
```

011 xor 110 = 101 です。

## コード

```python
A, B = map(int, input().split())
print(A ^ B)
```

計算量：O(1)

## 間違えやすいところ

- `^` は累乗ではありません。

## 覚えておきたいこと

`A xor A = 0` なので、xor は**同じ数でもとにもどせる**。
