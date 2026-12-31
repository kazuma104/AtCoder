# ABC443 A - Append s

[問題ページ](https://atcoder.jp/contests/abc443/tasks/abc443_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後に s をつける**

## 問題の要約

文字列 S の最後に `s` をつけて出力してください。

## 考え方

文字列を足します。

## 小さい例で確認

入力
```text
rabbit
```

出力
```text
rabbits
```

最後に s がつきます。

## コード

```python
print(input() + "s")
```

計算量：O(1)

## 間違えやすいところ

- 特別な複数形は考えません。

## 覚えておきたいこと

文字列は `+` でつなげる。
