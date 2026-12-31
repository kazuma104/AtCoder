# ABC481 A - Digits of A+B

[問題ページ](https://atcoder.jp/contests/abc481/tasks/abc481_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：和の桁数**

## 問題の要約

1 桁の整数 A, B の和の桁数を求めてください。

## 考え方

和を文字列に直して、長さを調べます。

## 小さい例で確認

入力
```text
4 6
```

出力
```text
2
```

10 は 2 桁です。

## コード

```python
A, B = map(int, input().split())
print(len(str(A + B)))
```

計算量：O(1)

## 間違えやすいところ

- A と B の桁数の和ではありません。

## 覚えておきたいこと

桁数は `len(str(x))`。
