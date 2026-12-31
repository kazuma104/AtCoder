# ABC392 B - Who is Missing?

[問題ページ](https://atcoder.jp/contests/abc392/tasks/abc392_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ないものを順に集める**

## 問題の要約

1〜N のうち、列 A に含まれないものの個数と、それを小さい順に出力してください。

- N ≤ 1000

## 考え方

A を集合にして、1 から N まで順に、含まれないものを集めます。

## 小さい例で確認

入力
```text
10 3
3 9 2
```

出力
```text
7
1 4 5 6 7 8 10
```

7 個です。

## コード

```python
N, M = map(int, input().split())
A = set(map(int, input().split()))
X = [i for i in range(1, N + 1) if i not in A]
print(len(X))
print(*X)
```

計算量：O(N)

## 間違えやすいところ

- 1 つもないときは、0 と空の行を出力します。

## 覚えておきたいこと

ないものは **`not in` で集める**。
