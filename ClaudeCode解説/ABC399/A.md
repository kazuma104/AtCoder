# ABC399 A - Hamming Distance

[問題ページ](https://atcoder.jp/contests/abc399/tasks/abc399_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：違う場所を数える**

## 問題の要約

同じ長さの文字列 S, T で、文字が違う場所の個数を求めてください。

## 考え方

`zip` で同じ場所の文字を組にし、違うものを数えます。

## 小さい例で確認

入力
```text
6
abcarc
agcahc
```

出力
```text
2
```

2 文字目と 5 文字目です。

## コード

```python
N = int(input())
S = input()
T = input()
print(sum(s != t for s, t in zip(S, T)))
```

計算量：O(N)

## 間違えやすいところ

- 並べ替えてくらべてはいけません。

## 覚えておきたいこと

この個数を**ハミング距離**という。
