# ABC388 A - ?UPC

[問題ページ](https://atcoder.jp/contests/abc388/tasks/abc388_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：先頭の文字に続ける**

## 問題の要約

文字列 S の先頭の文字に、`UPC` をつなげて出力してください。

## 考え方

`S[0] + "UPC"` です。

## 小さい例で確認

入力
```text
Kyoto
```

出力
```text
KUPC
```

先頭は K です。

## コード

```python
print(input()[0] + "UPC")
```

計算量：O(1)

## 間違えやすいところ

- 先頭以外は使いません。

## 覚えておきたいこと

先頭は `[0]`。
