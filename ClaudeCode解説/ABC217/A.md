# ABC217 A - Lexicographic Order

[問題ページ](https://atcoder.jp/contests/abc217/tasks/abc217_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辞書順の比較**

## 問題の要約

違う文字列 S, T について、S が辞書順で T より前なら `Yes`、後なら `No` を出力してください。

## 考え方

Python の `<` は、文字列を辞書順でくらべます。

## 小さい例で確認

入力
```text
abc atcoder
```

出力
```text
Yes
```

2 文字目の b が t より前です。

## コード

```python
S, T = input().split()
print("Yes" if S < T else "No")
```

計算量：O(1)

## 間違えやすいところ

- 長さではくらべません。

## 覚えておきたいこと

文字列の `<` は**辞書順**。
