# ABC361 A - Insert

[問題ページ](https://atcoder.jp/contests/abc361/tasks/abc361_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：間に入れる**

## 問題の要約

列 A の K 番目のすぐ後ろに、X を入れて出力してください。

## 考え方

K 番目までと、その後ろに分けて、間に X をはさみます。

## 小さい例で確認

入力
```text
4 3 7
2 3 5 11
```

出力
```text
2 3 5 7 11
```

3 番目の後ろです。

## コード

```python
N, K, X = input().split()
A = input().split()
K = int(K)
print(*A[:K], X, *A[K:])
```

計算量：O(N)

## 間違えやすいところ

- K 番目の前ではなく、後ろです。

## 覚えておきたいこと

`A.insert(K, X)` でも同じことができる。
