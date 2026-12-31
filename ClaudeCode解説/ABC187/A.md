# ABC187 A - Large Digits

[問題ページ](https://atcoder.jp/contests/abc187/tasks/abc187_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：桁の和の大きい方**

## 問題の要約

3 桁の整数 A, B の、各桁の和のうち大きい方を出力してください。

## 考え方

それぞれの桁の和を計算し、`max` を取ります。

## 小さい例で確認

入力
```text
123 234
```

出力
```text
9
```

6 と 9 です。

## コード

```python
A, B = input().split()
print(max(sum(map(int, A)), sum(map(int, B))))
```

計算量：O(1)

## 間違えやすいところ

- 出力するのは、もとの整数ではなく桁の和です。

## 覚えておきたいこと

桁の和は `sum(map(int, 文字列))`。
