# ABC063 A - Restricted

[問題ページ](https://atcoder.jp/contests/abc063/tasks/abc063_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：計算してから分ける**

## 問題の要約

A + B を出力してください。10 以上なら、代わりに `error` と出力します。

## 考え方

先に和を計算し、10 以上かどうかで分けます。

## 小さい例で確認

入力
```text
6 3
```

出力
```text
9
```

6 + 3 = 9 です。

## コード

```python
A, B = map(int, input().split())
s = A + B
print("error" if s >= 10 else s)
```

計算量：O(1)

## 間違えやすいところ

- ちょうど 10 のときも `error` です。

## 覚えておきたいこと

「以上」は `>=`。
