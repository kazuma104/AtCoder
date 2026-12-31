# ABC374 A - Takahashi san 2

[問題ページ](https://atcoder.jp/contests/abc374/tasks/abc374_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：san で終わるか**

## 問題の要約

文字列が `san` で終わるなら `Yes`、違えば `No` を出力してください。

## 考え方

`endswith("san")` で調べます。

## 小さい例で確認

入力
```text
takahashisan
```

出力
```text
Yes
```

最後の 3 文字が san です。

## コード

```python
print("Yes" if input().endswith("san") else "No")
```

計算量：O(1)

## 間違えやすいところ

- 途中に san があるだけではいけません。

## 覚えておきたいこと

後ろの一致は `endswith`。
