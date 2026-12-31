# ABC205 A - kcal

[問題ページ](https://atcoder.jp/contests/abc205/tasks/abc205_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：割合の計算**

## 問題の要約

100 mL で A kcal の飲み物が B mL あります。何 kcal か求めてください。

## 考え方

1 mL は `A ÷ 100` kcal なので、`A × B ÷ 100` です。

## 小さい例で確認

入力
```text
45 200
```

出力
```text
90
```

45 の 2 倍です。

## コード

```python
A, B = map(int, input().split())
print(A * B / 100)
```

計算量：O(1)

## 間違えやすいところ

- 答えは小数のことがあるので、`//` は使いません。

## 覚えておきたいこと

割り算は最後にすると、誤差が少ない。
