# ABC257 A - A to Z String 2

[問題ページ](https://atcoder.jp/contests/abc257/tasks/abc257_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：N 文字ずつのまとまり**

## 問題の要約

A を N 個、B を N 個、…、Z を N 個つなげた文字列の、X 番目の文字を求めてください。

## 考え方

0 から数えると、X − 1 番目の文字は `(X − 1) // N` 番目のアルファベットです。

## 小さい例で確認

入力
```text
1 3
```

出力
```text
C
```

ABC… の 3 番目です。

## コード

```python
N, X = map(int, input().split())
print("ABCDEFGHIJKLMNOPQRSTUVWXYZ"[(X - 1) // N])
```

計算量：O(1)

## 間違えやすいところ

- X をそのまま N で割ると、まとまりの最後の文字でずれます。

## 覚えておきたいこと

N 個ずつのまとまりの番号は **(X − 1) // N**。
