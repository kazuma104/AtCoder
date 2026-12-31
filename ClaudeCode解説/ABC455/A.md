# ABC455 A - 455

[問題ページ](https://atcoder.jp/contests/abc455/tasks/abc455_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2つの条件**

## 問題の要約

`A ≠ B` かつ `B = C` なら `Yes`、違えば `No` を出力してください。

## 考え方

条件を `and` でつなぎます。Python では `A != B == C` とも書けます。

## 小さい例で確認

入力
```text
4 5 5
```

出力
```text
Yes
```

4 と 5 は違い、5 と 5 は同じです。

## コード

```python
A, B, C = map(int, input().split())
print("Yes" if A != B and B == C else "No")
```

計算量：O(1)

## 間違えやすいところ

- 3 つとも同じときは `No` です。

## 覚えておきたいこと

「かつ」は `and`。
