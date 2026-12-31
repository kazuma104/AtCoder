# ABC174 A - Air Conditioner

[問題ページ](https://atcoder.jp/contests/abc174/tasks/abc174_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：30 度以上か**

## 問題の要約

室温 X が 30 度以上なら `Yes`、そうでなければ `No` を出力してください。

## 考え方

`X >= 30` を調べます。

## 小さい例で確認

入力
```text
25
```

出力
```text
No
```

25 度は 30 度より低いです。

## コード

```python
print("Yes" if int(input()) >= 30 else "No")
```

計算量：O(1)

## 間違えやすいところ

- ちょうど 30 度も `Yes` です。

## 覚えておきたいこと

「以上」は `>=`。
