# ABC148 B - Strings with the Same Length

[問題ページ](https://atcoder.jp/contests/abc148/tasks/abc148_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：交互につなげる**

## 問題の要約

同じ長さの文字列 S, T を、S の 1 文字目、T の 1 文字目、S の 2 文字目、… と交互に並べて出力してください。

## 考え方

`zip(S, T)` で同じ場所の文字を組にし、2 つずつつなげます。

## 小さい例で確認

入力
```text
2
ip cc
```

出力
```text
icpc
```

i, c, p, c です。

## コード

```python
N = int(input())
S, T = input().split()
print("".join(s + t for s, t in zip(S, T)))
```

計算量：O(N)

## 間違えやすいところ

- T ではなく S から始めます。

## 覚えておきたいこと

交互に並べるのは `zip`。
