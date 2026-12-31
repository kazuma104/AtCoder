# ABC172 B - Minor Change

[問題ページ](https://atcoder.jp/contests/abc172/tasks/abc172_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：違う場所を数える**

## 問題の要約

同じ長さの文字列 S, T があります。S の文字を 1 つずつ変えて T にする、最小の回数を求めてください。

- 長さは 2 × 10^5 以下

## 考え方

1 回で直せるのは 1 か所だけなので、同じ場所の文字が**違う場所の数**が答えです。

## 小さい例で確認

入力
```text
cupofcoffee
cupofhottea
```

出力
```text
4
```

4 か所が違います。

## コード

```python
S = input()
T = input()
print(sum(a != b for a, b in zip(S, T)))
```

計算量：O(|S|)

## 間違えやすいところ

- 文字の順番は入れかえられません。

## 覚えておきたいこと

同じ場所の比較は `zip`。
