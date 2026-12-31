# ABC459 A - Hell, World!

[問題ページ](https://atcoder.jp/contests/abc459/tasks/abc459_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：X 文字目を取り除く**

## 問題の要約

`HelloWorld` の X 文字目だけを取り除いて出力してください。

## 考え方

X 文字目より前と、後ろをつなげます。

## 小さい例で確認

入力
```text
5
```

出力
```text
HellWorld
```

o を取り除きます。

## コード

```python
X = int(input())
S = "HelloWorld"
print(S[:X - 1] + S[X:])
```

計算量：O(1)

## 間違えやすいところ

- `replace` だと、同じ文字が全部消えます。

## 覚えておきたいこと

X 文字目の前は `S[:X − 1]`、後は `S[X:]`。
