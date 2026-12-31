# ABC413 A - Content Too Large

[問題ページ](https://atcoder.jp/contests/abc413/tasks/abc413_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：合計とくらべる**

## 問題の要約

N 個の品物の大きさの合計が、カバンの大きさ M 以下なら `Yes`、違えば `No` を出力してください。

## 考え方

合計を計算してくらべます。

## 小さい例で確認

入力
```text
5 15
3 1 4 1 5
```

出力
```text
Yes
```

合計は 14 です。

## コード

```python
N, M = map(int, input().split())
print("Yes" if sum(map(int, input().split())) <= M else "No")
```

計算量：O(N)

## 間違えやすいところ

- ちょうど M でも入ります。

## 覚えておきたいこと

全部入るかは**合計**で決まる。
