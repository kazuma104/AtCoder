# ABC336 A - Long Loong

[問題ページ](https://atcoder.jp/contests/abc336/tasks/abc336_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：o をくり返す**

## 問題の要約

`L`、N 個の `o`、`n`、`g` をつなげた文字列を出力してください。

## 考え方

`"o" * N` を間にはさみます。

## 小さい例で確認

入力
```text
2
```

出力
```text
Loong
```

o が 2 つです。

## コード

```python
print("L" + "o" * int(input()) + "ng")
```

計算量：O(1)

## 間違えやすいところ

- 先頭の L だけ大文字です。

## 覚えておきたいこと

くり返しは `"文字" * 回数`。
