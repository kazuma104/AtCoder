# ABC281 A - Count Down

[問題ページ](https://atcoder.jp/contests/abc281/tasks/abc281_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：逆に数える**

## 問題の要約

N から 0 まで、大きい順に 1 行ずつ出力してください。

## 考え方

`range(N, -1, -1)` は、N から 0 まで 1 ずつ減ります。

## 小さい例で確認

入力
```text
3
```

出力
```text
3
2
1
0
```

4 行です。

## コード

```python
for i in range(int(input()), -1, -1):
    print(i)
```

計算量：O(N)

## 間違えやすいところ

- 終わりを 0 にすると、0 が出力されません。

## 覚えておきたいこと

逆の `range` は `range(始まり, 終わりの1つ先, -1)`。
