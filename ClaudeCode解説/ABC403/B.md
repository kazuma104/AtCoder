# ABC403 B - Four Hidden

[問題ページ](https://atcoder.jp/contests/abc403/tasks/abc403_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重ねる場所を全部試す**

## 問題の要約

小文字と `?`（どの文字にもなれる）の文字列 T と、文字列 U があります。`?` をうまく決めて、T の中に U が続いて出るようにできるなら `Yes`、できないなら `No` を出力してください。

- |T| ≤ 10

## 考え方

U を重ねる場所を全部試します。どの文字も、「T が `?`」か「T と U が同じ」なら合います。

## 小さい例で確認

入力
```text
tak??a?h?
nashi
```

出力
```text
Yes
```

`ta` の後の `k??a?h?` に重ねられます。

## コード

```python
T = input()
U = input()
ok = False
for i in range(len(T) - len(U) + 1):
    if all(T[i + j] in ("?", U[j]) for j in range(len(U))):
        ok = True
print("Yes" if ok else "No")
```

計算量：O(|T| × |U|)

## 間違えやすいところ

- U の全部の文字が合う必要があります。

## 覚えておきたいこと

何でもよい文字があるときは、**「? か同じ」**で調べる。
