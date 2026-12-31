# ABC048 A - AtCoder *** Contest

[問題ページ](https://atcoder.jp/contests/abc048/tasks/abc048_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中の単語の1文字目**

## 問題の要約

`AtCoder s Contest` という名前が与えられます。s の先頭の大文字を x として、`A x C` をつなげた 3 文字を出力してください。

## 考え方

`split()` で 3 つの単語に分け、真ん中の単語の 1 文字目 `[1][0]` を取り出します。前後に A と C をつなげます。

## 小さい例で確認

入力
```text
AtCoder Regular Contest
```

出力
```text
ARC
```

真ん中の単語は Regular です。

## コード

```python
words = input().split()
print("A" + words[1][0] + "C")
```

計算量：O(1)

## 間違えやすいところ

- `[1]` は 2 番目の単語、`[0]` はその 1 文字目です。

## 覚えておきたいこと

空白で区切られた言葉は、`split()` で分ける。
