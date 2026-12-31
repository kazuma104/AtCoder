# ABC293 A - Swap Odd and Even

[問題ページ](https://atcoder.jp/contests/abc293/tasks/abc293_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2文字ずつ入れかえる**

## 問題の要約

長さが偶数の文字列の、1 と 2 文字目、3 と 4 文字目、… を入れかえて出力してください。

## 考え方

2 つおきに進み、`S[i + 1] + S[i]` の順でつなげます。

## 小さい例で確認

入力
```text
abcdef
```

出力
```text
badcfe
```

ab → ba、cd → dc、ef → fe です。

## コード

```python
S = input()
print("".join(S[i + 1] + S[i] for i in range(0, len(S), 2)))
```

計算量：O(|S|)

## 間違えやすいところ

- 1 つずつ進むと、入れかえたものをまた入れかえてしまいます。

## 覚えておきたいこと

2 つずつの処理は `range(0, n, 2)`。
