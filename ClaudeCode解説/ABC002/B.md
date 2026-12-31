# ABC002 B - 罠

[問題ページ](https://atcoder.jp/contests/abc002/tasks/abc002_2) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字列**

## 問題の要約

文字列 W から母音 a, i, u, e, o を全部取り除いて出力してください。

## 考え方

1文字ずつ見て、**母音でない文字だけを残します**。

`c not in "aiueo"` で「c は母音ではない」と判定できます。残した文字は `"".join(...)` で1つの文字列につなげます。

## 小さい例で確認

入力
```text
banana
```

出力
```text
bnn
```

`b a n a n a` から a を3つ除くと `bnn` です。

## コード

```python
W = input()
print("".join(c for c in W if c not in "aiueo"))
```

計算量：O(|W|)

## 間違えやすいところ

- `replace` で1種類だけ消しても足りません。5種類とも消す必要があります。

## 覚えておきたいこと

文字列から選んで残すときは「1文字ずつ見て `join`」。
