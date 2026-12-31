# ABC063 B - Varied

[問題ページ](https://atcoder.jp/contests/abc063/tasks/abc063_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重なりがないか**

## 問題の要約

文字列 S の文字が全部違うなら `yes`、同じ文字があるなら `no` を出力してください。

## 考え方

S を `set` に入れると、同じ文字は 1 つになります。個数がもとの長さと同じなら、全部違います。

## 小さい例で確認

入力
```text
uncopyrightable
```

出力
```text
yes
```

同じ文字は 1 つもありません。

## コード

```python
S = input()
print("yes" if len(set(S)) == len(S) else "no")
```

計算量：O(|S|)

## 間違えやすいところ

- 出力は小文字の `yes` と `no` です。

## 覚えておきたいこと

重なりがあるかは、**`set` にして個数をくらべる**。
