# ABC050 A - Addition and Subtraction Easy

[問題ページ](https://atcoder.jp/contests/abc050/tasks/abc050_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：記号で分ける**

## 問題の要約

`A op B` の形の式（op は `+` か `-`）を計算してください。

## 考え方

空白で 3 つに分け、真ん中の記号で場合分けします。

## 小さい例で確認

入力
```text
5 - 7
```

出力
```text
-2
```

5 − 7 = −2 です。

## コード

```python
A, op, B = input().split()
if op == "+":
    print(int(A) + int(B))
else:
    print(int(A) - int(B))
```

計算量：O(1)

## 間違えやすいところ

- A と B は、整数に直してから計算します。

## 覚えておきたいこと

`split()` の結果は、**文字列**。計算する前に `int()`。
