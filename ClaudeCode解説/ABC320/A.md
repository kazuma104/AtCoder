# ABC320 A - Leyland Number

[問題ページ](https://atcoder.jp/contests/abc320/tasks/abc320_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：式の通りに計算する**

## 問題の要約

`A^B + B^A` を求めてください。

## 考え方

`A ** B + B ** A` と書きます。

## 小さい例で確認

入力
```text
2 8
```

出力
```text
320
```

256 + 64 です。

## コード

```python
A, B = map(int, input().split())
print(A ** B + B ** A)
```

計算量：O(1)

## 間違えやすいところ

- `^` は xor なので使えません。

## 覚えておきたいこと

`**` は `+` より先に計算される。
