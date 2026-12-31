# ABC457 A - Array

[問題ページ](https://atcoder.jp/contests/abc457/tasks/abc457_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：X 番目の値**

## 問題の要約

長さ N の列の、X 番目の値を出力してください。

## 考え方

リストは 0 から数えるので、`A[X − 1]` です。

## 小さい例で確認

入力
```text
4
3 8 2 5
2
```

出力
```text
8
```

2 番目です。

## コード

```python
N = int(input())
A = input().split()
print(A[int(input()) - 1])
```

計算量：O(N)

## 間違えやすいところ

- `A[X]` だと、1 つ後ろになります。

## 覚えておきたいこと

X 番目は `[X − 1]`。
