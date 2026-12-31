# ABC051 A - Haiku

[問題ページ](https://atcoder.jp/contests/abc051/tasks/abc051_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字のおきかえ**

## 問題の要約

カンマで区切られた文字列 s の、カンマを空白に変えて出力してください。

## 考え方

`s.replace(",", " ")` で、全部のカンマを空白におきかえられます。

## 小さい例で確認

入力
```text
happy,newyear,enjoy
```

出力
```text
happy newyear enjoy
```

2 つのカンマが空白になりました。

## コード

```python
print(input().replace(",", " "))
```

計算量：O(1)

## 間違えやすいところ

- `replace` は、もとの文字列を変えずに、新しい文字列を返します。

## 覚えておきたいこと

決まった文字の変換は `replace`。
