# ABC169 A - Multiplication 1

[問題ページ](https://atcoder.jp/contests/abc169/tasks/abc169_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：掛け算**

## 問題の要約

A × B を求めてください。

## 考え方

整数に直して掛けます。

## 小さい例で確認

入力
```text
2 5
```

出力
```text
10
```

2 × 5 = 10 です。

## コード

```python
A, B = map(int, input().split())
print(A * B)
```

計算量：O(1)

## 間違えやすいところ

- 文字列のままでは掛け算できません。

## 覚えておきたいこと

空白区切りの整数は `map(int, input().split())`。
