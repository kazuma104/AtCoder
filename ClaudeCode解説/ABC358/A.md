# ABC358 A - Welcome to AtCoder Land

[問題ページ](https://atcoder.jp/contests/abc358/tasks/abc358_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2つとも同じか**

## 問題の要約

2 つの文字列 S, T が、`AtCoder` と `Land` なら `Yes`、違えば `No` を出力してください。

## 考え方

行全体が `AtCoder Land` と同じかを調べるのが簡単です。

## 小さい例で確認

入力
```text
AtCoder Land
```

出力
```text
Yes
```

両方とも同じです。

## コード

```python
print("Yes" if input().split() == ["AtCoder", "Land"] else "No")
```

計算量：O(1)

## 間違えやすいところ

- 大文字と小文字も合っている必要があります。

## 覚えておきたいこと

リスト同士も `==` でくらべられる。
