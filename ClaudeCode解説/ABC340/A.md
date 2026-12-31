# ABC340 A - Arithmetic Progression

[問題ページ](https://atcoder.jp/contests/abc340/tasks/abc340_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：等差数列を作る**

## 問題の要約

最初が A、最後が B、差が D の等差数列を出力してください。

## 考え方

`range(A, B + 1, D)` がちょうどその数列です。

## 小さい例で確認

入力
```text
3 9 2
```

出力
```text
3 5 7 9
```

2 ずつ増えます。

## コード

```python
A, B, D = map(int, input().split())
print(*range(A, B + 1, D))
```

計算量：O(個数)

## 間違えやすいところ

- 終わりを `B + 1` にしないと、B が含まれません。

## 覚えておきたいこと

同じ差の数列は `range(始まり, 終わり, 差)`。
