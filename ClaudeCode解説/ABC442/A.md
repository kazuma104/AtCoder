# ABC442 A - Count .

[問題ページ](https://atcoder.jp/contests/abc442/tasks/abc442_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：i と j を数える**

## 問題の要約

文字列の中の、`i` と `j` の個数の合計を求めてください。

## 考え方

それぞれ `count` で数えて足します。

## 小さい例で確認

入力
```text
beginner
```

出力
```text
1
```

i が 1 個です。

## コード

```python
S = input()
print(S.count("i") + S.count("j"))
```

計算量：O(1)

## 間違えやすいところ

- `count("ij")` だと、続けて並んだものしか数えません。

## 覚えておきたいこと

複数の文字は、**別々に数えて足す**。
