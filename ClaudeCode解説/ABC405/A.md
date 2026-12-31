# ABC405 A - Is it rated?

[問題ページ](https://atcoder.jp/contests/abc405/tasks/abc405_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：Div ごとの範囲**

## 問題の要約

Div.1 は 1600〜2999、Div.2 は 1200〜2399 のレートの人が対象です。レート R の人が Div.X の対象なら `Yes`、違えば `No` を出力してください。

## 考え方

X で範囲を分けて調べます。

## 小さい例で確認

入力
```text
2000 1
```

出力
```text
Yes
```

1600 以上 2999 以下です。

## コード

```python
R, X = map(int, input().split())
if X == 1:
    ok = 1600 <= R <= 2999
else:
    ok = 1200 <= R <= 2399
print("Yes" if ok else "No")
```

計算量：O(1)

## 間違えやすいところ

- 両はしを含みます。

## 覚えておきたいこと

条件が変わるときは、**先に場合を分ける**。
