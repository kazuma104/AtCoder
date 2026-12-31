# ABC029 B - カキ

[問題ページ](https://atcoder.jp/contests/abc029/tasks/abc029_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字が含まれるか**

## 問題の要約

12 個の文字列のうち、文字 `r` を含むものの個数を求めてください。

## 考え方

`"r" in s` は、s に r が含まれるときに True になります。12 回くり返し、True の個数を数えます。

## 小さい例で確認

入力
```text
january
february
march
april
may
june
july
august
september
october
november
december
```

出力
```text
8
```

may, june, july, august 以外の 8 個です。

## コード

```python
print(sum("r" in input() for _ in range(12)))
```

計算量：O(1)

## 間違えやすいところ

- 1 つの文字列に r が何回出てきても、1 個と数えます。

## 覚えておきたいこと

含まれるかは `in`、個数は `sum` で数える。
