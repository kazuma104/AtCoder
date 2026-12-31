# ABC344 A - Spoiler

[問題ページ](https://atcoder.jp/contests/abc344/tasks/abc344_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両はしの部分だけ残す**

## 問題の要約

文字列に `|` がちょうど 2 個あります。2 つの `|` と、その間の文字を全部消して出力してください。

## 考え方

`split("|")` で分けると、「前」「間」「後ろ」の 3 つになります。前と後ろだけをつなげます。

## 小さい例で確認

入力
```text
atcoder|beginner|contest
```

出力
```text
atcodercontest
```

beginner が消えます。

## コード

```python
a, b, c = input().split("|")
print(a + c)
```

計算量：O(1)

## 間違えやすいところ

- 空の文字列になる部分があっても、分け方は 3 つのままです。

## 覚えておきたいこと

記号で分けるのは `split`。
