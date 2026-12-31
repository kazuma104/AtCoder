# ABC490 A - Checkout for Merchandise

[問題ページ](https://atcoder.jp/contests/abc490/tasks/abc490_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：値段 × 個数を足す**

## 問題の要約

T シャツは 1 枚 A 円、缶バッジは 1 個 B 円です。X 枚と Y 個の代金の合計を求めてください。

## 考え方

`A × X + B × Y` です。

## 小さい例で確認

入力
```text
2000 300 2 3
```

出力
```text
4900
```

4000 + 900 です。

## コード

```python
A, B, X, Y = map(int, input().split())
print(A * X + B * Y)
```

計算量：O(1)

## 間違えやすいところ

- 入力は、値段が 2 つ、個数が 2 つの順です。

## 覚えておきたいこと

合計は**値段 × 個数の和**。
