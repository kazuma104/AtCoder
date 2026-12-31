# ABC338 A - Capitalized?

[問題ページ](https://atcoder.jp/contests/abc338/tasks/abc338_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：先頭だけ大文字か**

## 問題の要約

先頭が大文字で、残りが全部小文字なら `Yes`、違えば `No` を出力してください。

## 考え方

`S.capitalize()` は、先頭を大文字、残りを小文字にした文字列を返します。これがもとと同じかを調べます。

## 小さい例で確認

入力
```text
Capitalized
```

出力
```text
Yes
```

変わりません。

## コード

```python
S = input()
print("Yes" if S == S.capitalize() else "No")
```

計算量：O(1)

## 間違えやすいところ

- 1 文字だけの大文字も `Yes` です。

## 覚えておきたいこと

形の条件は、**その形に直しても変わらないか**で調べられる。
