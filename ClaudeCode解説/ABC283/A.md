# ABC283 A - Power

[問題ページ](https://atcoder.jp/contests/abc283/tasks/abc283_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：A の B 乗**

## 問題の要約

A の B 乗を求めてください。

## 考え方

`A ** B` です。

## 小さい例で確認

入力
```text
4 3
```

出力
```text
64
```

4 × 4 × 4 です。

## コード

```python
A, B = map(int, input().split())
print(A ** B)
```

計算量：O(1)

## 間違えやすいところ

- `^` は累乗ではなく xor です。

## 覚えておきたいこと

累乗は `**`。
