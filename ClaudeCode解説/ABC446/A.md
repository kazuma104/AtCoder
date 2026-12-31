# ABC446 A - Handmaid

[問題ページ](https://atcoder.jp/contests/abc446/tasks/abc446_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小文字に直して Of をつける**

## 問題の要約

名前 S の先頭の大文字を小文字に直し、前に `Of` をつけて出力してください。

## 考え方

先頭以外はもともと小文字なので、全体を `lower()` で小文字にすればよいです。

## 小さい例で確認

入力
```text
Glen
```

出力
```text
Ofglen
```

G が g になります。

## コード

```python
print("Of" + input().lower())
```

計算量：O(1)

## 間違えやすいところ

- `Of` の O は大文字のままです。

## 覚えておきたいこと

小文字に直すのは `lower()`。
