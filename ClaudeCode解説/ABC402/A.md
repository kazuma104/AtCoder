# ABC402 A - CBC

[問題ページ](https://atcoder.jp/contests/abc402/tasks/abc402_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大文字だけ残す**

## 問題の要約

文字列から、大文字だけを順に取り出して出力してください。

## 考え方

`isupper()` で大文字を選びます。

## 小さい例で確認

入力
```text
AtCoderBeginnerContest
```

出力
```text
ACBC
```

4 つの大文字です。

## コード

```python
print("".join(c for c in input() if c.isupper()))
```

計算量：O(|S|)

## 間違えやすいところ

- 大文字が 1 つもないときは、空の行になります。

## 覚えておきたいこと

文字を選ぶのは `join` と `if`。
