# ABC401 A - Status Code

[問題ページ](https://atcoder.jp/contests/abc401/tasks/abc401_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：百の位を見る**

## 問題の要約

整数 S が 200 以上 299 以下なら `Success`、違えば `Failure` を出力してください。

## 考え方

範囲をそのまま条件にします。

## 小さい例で確認

入力
```text
200
```

出力
```text
Success
```

範囲の中です。

## コード

```python
S = int(input())
print("Success" if 200 <= S <= 299 else "Failure")
```

計算量：O(1)

## 間違えやすいところ

- 両はしを含みます。

## 覚えておきたいこと

範囲の条件は `a <= x <= b`。
