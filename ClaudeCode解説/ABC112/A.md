# ABC112 A - Programming Education

[問題ページ](https://atcoder.jp/contests/abc112/tasks/abc112_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：入力の形が変わる**

## 問題の要約

最初の整数が 1 なら `Hello World` と出力し、2 なら、続く 2 つの整数 A, B の和を出力してください。

## 考え方

先に N だけを読みます。N = 2 のときだけ、続きの 2 行を読んで足します。

## 小さい例で確認

入力
```text
2
3
5
```

出力
```text
8
```

3 + 5 = 8 です。

## コード

```python
N = int(input())
if N == 1:
    print("Hello World")
else:
    A = int(input())
    B = int(input())
    print(A + B)
```

計算量：O(1)

## 間違えやすいところ

- N = 1 のときに続きを読もうとすると、入力がなくてエラーになります。

## 覚えておきたいこと

入力は、**必要になってから**読めばよい。
