# ABC453 A - Trimo

[問題ページ](https://atcoder.jp/contests/abc453/tasks/abc453_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：先頭の o を取る**

## 問題の要約

文字列の先頭に続く `o` を、全部取り除いて出力してください。

## 考え方

`lstrip("o")` は、左に続く `o` を全部取り除きます。

## 小さい例で確認

入力
```text
5
ooaoo
```

出力
```text
aoo
```

途中や後ろの o は残ります。

## コード

```python
N = int(input())
print(input().lstrip("o"))
```

計算量：O(N)

## 間違えやすいところ

- `replace` や `strip` だと、ほかの o も消えてしまいます。

## 覚えておきたいこと

左だけは `lstrip`、右だけは `rstrip`。
