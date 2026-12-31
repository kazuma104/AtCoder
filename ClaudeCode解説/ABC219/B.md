# ABC219 B - Maritozzo

[問題ページ](https://atcoder.jp/contests/abc219/tasks/abc219_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：番号の文字列をつなげる**

## 問題の要約

文字列 S_1, S_2, S_3 と、`1, 2, 3` だけの文字列 T があります。T の文字を順に、対応する文字列に変えてつなげてください。

## 考え方

S をリストに入れておき、T の文字を整数に直して、その番号の文字列を取り出します。`join` でまとめてつなげます。

## 小さい例で確認

入力
```text
mari
to
zzo
1321
```

出力
```text
marizzotomari
```

S_1, S_3, S_2, S_1 です。

## コード

```python
S = [input() for _ in range(3)]
T = input()
print("".join(S[int(c) - 1] for c in T))
```

計算量：O(出力の長さ)

## 間違えやすいところ

- 番号は 1 から、リストは 0 から数えます。

## 覚えておきたいこと

番号で選ぶものは**リスト**に入れる。
