# ABC224 A - Tires

[問題ページ](https://atcoder.jp/contests/abc224/tasks/abc224_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後の文字で分ける**

## 問題の要約

文字列 S は `er` か `ist` で終わります。どちらで終わるかを出力してください。

## 考え方

最後の 1 文字が r なら `er`、t なら `ist` です。

## 小さい例で確認

入力
```text
atcoder
```

出力
```text
er
```

最後は r です。

## コード

```python
print("er" if input()[-1] == "r" else "ist")
```

計算量：O(1)

## 間違えやすいところ

- 全部をくらべなくても、違いが出る 1 文字だけで分かります。

## 覚えておきたいこと

後ろが一致するかは `S.endswith("er")` でも調べられる。
