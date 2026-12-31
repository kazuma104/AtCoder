# ABC149 A - Strings

[問題ページ](https://atcoder.jp/contests/abc149/tasks/abc149_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：逆につなげる**

## 問題の要約

2 つの文字列 S, T を、T, S の順につなげて出力してください。

## 考え方

2 つを別々に受け取り、`T + S` とします。

## 小さい例で確認

入力
```text
oder atc
```

出力
```text
atcoder
```

atc の後ろに oder です。

## コード

```python
S, T = input().split()
print(T + S)
```

計算量：O(1)

## 間違えやすいところ

- 間に空白は入れません。

## 覚えておきたいこと

文字列は `+` でつながる。
