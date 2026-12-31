# ABC065 A - Expired?

[問題ページ](https://atcoder.jp/contests/abc065/tasks/abc065_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：期限を過ぎた日数で分ける**

## 問題の要約

賞味期限の A 日前に買い、買ってから B 日後に食べました。期限を過ぎていなければ `delicious`、過ぎた日数が X 日以内なら `safe`、それより過ぎていれば `dangerous` を出力してください。

## 考え方

過ぎた日数は `B − A` です。

- 0 以下：delicious
- X 以下：safe
- それより大きい：dangerous

## 小さい例で確認

入力
```text
4 3 6
```

出力
```text
safe
```

3 日過ぎていますが、4 日以内です。

## コード

```python
X, A, B = map(int, input().split())
late = B - A
if late <= 0:
    print("delicious")
elif late <= X:
    print("safe")
else:
    print("dangerous")
```

計算量：O(1)

## 間違えやすいところ

- A = B（ちょうど期限の日）は、過ぎていないので `delicious` です。

## 覚えておきたいこと

大事な量（ここでは過ぎた日数）を、**1 つの変数に**してから分ける。
