# ABC215 A - Your First Judge

[問題ページ](https://atcoder.jp/contests/abc215/tasks/abc215_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字列が同じか**

## 問題の要約

S が `Hello,World!` と完全に同じなら `AC`、違えば `WA` を出力してください。

## 考え方

`==` でくらべるだけです。

## 小さい例で確認

入力
```text
Hello,World!
```

出力
```text
AC
```

全く同じです。

## コード

```python
print("AC" if input() == "Hello,World!" else "WA")
```

計算量：O(1)

## 間違えやすいところ

- 大文字と小文字は別の文字です。空白もありません。

## 覚えておきたいこと

文字列の比較は `==`。
