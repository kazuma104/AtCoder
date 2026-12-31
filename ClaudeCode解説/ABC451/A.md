# ABC451 A - illegal

[問題ページ](https://atcoder.jp/contests/abc451/tasks/abc451_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長さが5の倍数か**

## 問題の要約

文字列の長さが 5 の倍数なら `Yes`、違えば `No` を出力してください。

## 考え方

長さを 5 で割った余りを調べます。

## 小さい例で確認

入力
```text
abcde
```

出力
```text
Yes
```

5 文字です。

## コード

```python
print("Yes" if len(input()) % 5 == 0 else "No")
```

計算量：O(1)

## 間違えやすいところ

- 10 文字も `Yes` です。

## 覚えておきたいこと

倍数かは**余りが 0** か。
