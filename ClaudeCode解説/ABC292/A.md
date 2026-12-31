# ABC292 A - CAPS LOCK

[問題ページ](https://atcoder.jp/contests/abc292/tasks/abc292_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大文字に変える**

## 問題の要約

小文字の文字列を、全部大文字に変えて出力してください。

## 考え方

`upper()` を使います。

## 小さい例で確認

入力
```text
abc
```

出力
```text
ABC
```

全部大文字になります。

## コード

```python
print(input().upper())
```

計算量：O(1)

## 間違えやすいところ

- `upper()` は新しい文字列を返します。もとの文字列は変わりません。

## 覚えておきたいこと

大文字は `upper()`、小文字は `lower()`。
