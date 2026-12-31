# ABC418 A - I'm a teapot

[問題ページ](https://atcoder.jp/contests/abc418/tasks/abc418_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：tea で終わるか**

## 問題の要約

文字列が `tea` で終わるなら `Yes`、違えば `No` を出力してください。

## 考え方

`endswith` で調べます。

## 小さい例で確認

入力
```text
8
greentea
```

出力
```text
Yes
```

最後の 3 文字が tea です。

## コード

```python
N = int(input())
print("Yes" if input().endswith("tea") else "No")
```

計算量：O(1)

## 間違えやすいところ

- 3 文字より短いときも、`endswith` ならエラーになりません。

## 覚えておきたいこと

後ろの一致は `endswith`。
