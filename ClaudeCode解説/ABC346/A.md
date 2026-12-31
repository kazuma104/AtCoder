# ABC346 A - Adjacent Product

[問題ページ](https://atcoder.jp/contests/abc346/tasks/abc346_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：となり同士を掛ける**

## 問題の要約

列 A の、となり同士の積を順に出力してください。

## 考え方

i 番目と i + 1 番目を掛けます。結果は N − 1 個です。

## 小さい例で確認

入力
```text
3
3 4 6
```

出力
```text
12 24
```

3 × 4 と 4 × 6 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
print(*[A[i] * A[i + 1] for i in range(N - 1)])
```

計算量：O(N)

## 間違えやすいところ

- N 回くり返すと、範囲の外になります。

## 覚えておきたいこと

となり同士は `range(N - 1)`。
