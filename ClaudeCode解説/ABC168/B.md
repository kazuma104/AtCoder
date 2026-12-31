# ABC168 B - ... (Triple Dots)

[問題ページ](https://atcoder.jp/contests/abc168/tasks/abc168_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長いときだけ切る**

## 問題の要約

文字列 S の長さが K 以下ならそのまま、K より長ければ先頭 K 文字の後ろに `...` をつけて出力してください。

## 考え方

長さをくらべて分けます。先頭の K 文字は `S[:K]` です。

## 小さい例で確認

入力
```text
7
nikoandsolstice
```

出力
```text
nikoand...
```

先頭の 7 文字と `...` です。

## コード

```python
K = int(input())
S = input()
print(S if len(S) <= K else S[:K] + "...")
```

計算量：O(1)

## 間違えやすいところ

- ちょうど K 文字のときは、`...` をつけません。

## 覚えておきたいこと

先頭の K 文字は `[:K]`。
