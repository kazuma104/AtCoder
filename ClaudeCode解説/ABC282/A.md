# ABC282 A - Generalized ABC

[問題ページ](https://atcoder.jp/contests/abc282/tasks/abc282_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：先頭から K 文字**

## 問題の要約

A から順に、大文字を K 個つなげて出力してください。

## 考え方

26 文字の文字列から、先頭の K 文字を取り出します。

## 小さい例で確認

入力
```text
3
```

出力
```text
ABC
```

3 文字です。

## コード

```python
print("ABCDEFGHIJKLMNOPQRSTUVWXYZ"[:int(input())])
```

計算量：O(1)

## 間違えやすいところ

- K は個数なので、`[:K]` でちょうどです。

## 覚えておきたいこと

先頭の K 文字は `[:K]`。
