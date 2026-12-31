# ABC184 A - Determinant

[問題ページ](https://atcoder.jp/contests/abc184/tasks/abc184_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：式の通りに計算する**

## 問題の要約

2×2 の行列 (a b / c d) の行列式 `ad − bc` を求めてください。

## 考え方

4 つの数を読み、式の通りに計算します。

## 小さい例で確認

入力
```text
1 2
3 4
```

出力
```text
-2
```

4 − 6 = −2 です。

## コード

```python
a, b = map(int, input().split())
c, d = map(int, input().split())
print(a * d - b * c)
```

計算量：O(1)

## 間違えやすいところ

- 掛けるのは、ななめ同士です。

## 覚えておきたいこと

入力の形と、変数の場所を確かめる。
