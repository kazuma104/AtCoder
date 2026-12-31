# ABC196 A - Difference Max

[問題ページ](https://atcoder.jp/contests/abc196/tasks/abc196_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい方から小さい方を引く**

## 問題の要約

`a ≤ x ≤ b`、`c ≤ y ≤ d` のとき、`x − y` の最大を求めてください。

## 考え方

x をなるべく大きく（b）、y をなるべく小さく（c）します。

## 小さい例で確認

入力
```text
0 10
0 10
```

出力
```text
10
```

10 − 0 です。

## コード

```python
a, b = map(int, input().split())
c, d = map(int, input().split())
print(b - c)
```

計算量：O(1)

## 間違えやすいところ

- `b − d` ではありません。

## 覚えておきたいこと

差を大きくするには、**最大から最小を引く**。
