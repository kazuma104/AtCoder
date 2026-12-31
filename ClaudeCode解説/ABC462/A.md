# ABC462 A - Secret Numbers

[問題ページ](https://atcoder.jp/contests/abc462/tasks/abc462_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：数字だけ残す**

## 問題の要約

小文字と数字の文字列から、数字だけを順に取り出して出力してください。

## 考え方

`isdigit()` で数字を選びます。

## 小さい例で確認

入力
```text
a1b23c
```

出力
```text
123
```

順番はそのままです。

## コード

```python
print("".join(c for c in input() if c.isdigit()))
```

計算量：O(|S|)

## 間違えやすいところ

- 整数に直すと、先頭の 0 が消えてしまいます。

## 覚えておきたいこと

数字かどうかは `isdigit()`。
