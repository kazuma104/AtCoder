# ABC338 B - Frequency

[問題ページ](https://atcoder.jp/contests/abc338/tasks/abc338_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数の最大で、早い文字**

## 問題の要約

文字列に一番多く出てくる文字を求めてください。同じ個数なら、アルファベット順で早い方です。

## 考え方

`abc…z` の順に個数を調べ、最大のものを選びます。Python の `max` は、同じ値が何個もあるとき、**最初のもの**を返すので、a から順に渡せば早い方が選ばれます。

## 小さい例で確認

入力
```text
commencement
```

出力
```text
e
```

e と m が 3 回ずつで、e の方が早いです。

## コード

```python
S = input()
print(max("abcdefghijklmnopqrstuvwxyz", key=S.count))
```

計算量：O(26 × |S|)

## 間違えやすいところ

- 文字列に出てくる順ではなく、アルファベット順です。

## 覚えておきたいこと

`max` は、同じ値なら**先に出たもの**を返す。
