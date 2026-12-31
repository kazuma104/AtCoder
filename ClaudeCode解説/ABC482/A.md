# ABC482 A - Nigiri

[問題ページ](https://atcoder.jp/contests/abc482/tasks/abc482_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数の偶奇**

## 問題の要約

文字列に含まれる `o` の個数が奇数なら `odd`、偶数なら `even` を出力してください。

## 考え方

`count` で数え、2 で割った余りを調べます。

## 小さい例で確認

入力
```text
o.oo
```

出力
```text
odd
```

3 個です。

## コード

```python
print("odd" if input().count("o") % 2 == 1 else "even")
```

計算量：O(1)

## 間違えやすいところ

- 0 個は偶数です。

## 覚えておきたいこと

偶奇は **2 で割った余り**。
