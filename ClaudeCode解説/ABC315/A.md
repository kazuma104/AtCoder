# ABC315 A - tcdr

[問題ページ](https://atcoder.jp/contests/abc315/tasks/abc315_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：母音を取り除く**

## 問題の要約

文字列から `a, e, i, o, u` を全部取り除いて出力してください。

## 考え方

母音でない文字だけをつなげます。

## 小さい例で確認

入力
```text
atcoder
```

出力
```text
tcdr
```

a, o, e が消えます。

## コード

```python
print("".join(c for c in input() if c not in "aeiou"))
```

計算量：O(|S|)

## 間違えやすいところ

- 残りの文字の順番は変えません。

## 覚えておきたいこと

取り除くのは、**残すものを集める**。
