# ABC156 D - Bouquet

[問題ページ](https://atcoder.jp/contests/abc156/tasks/abc156_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きな n の組み合わせ**

## 問題の要約

n 種類の花から1本以上を選びます。ただし、ちょうど a 本と、ちょうど b 本はいけません。選び方は何通りですか。10^9+7 で割った余りを求めてください。

- n ≤ 10^9、a, b ≤ 2×10^5

## 考え方

全部の選び方 `2^n` から、いけないものを引きます。

```
2^n − 1 − C(n, a) − C(n, b)
```

（1 は、0本を選ぶ場合です。）

`2^n` は `pow(2, n, MOD)` ですぐに計算できます。

`C(n, a)` は、n が大きいので階乗の表は作れません。しかし a は小さいので、`n × (n−1) × ... ÷ (1 × 2 × ...)` と、分子も分母も **a 個だけ**掛ければ計算できます。

## 小さい例で確認

入力
```text
4 1 3
```

出力
```text
7
```

16 − 1 − 4 − 4 = 7 通りです。

## コード

```python
n, a, b = map(int, input().split())
MOD = 10**9 + 7


def comb(n, r):
    top = bottom = 1
    for i in range(r):
        top = top * (n - i) % MOD
        bottom = bottom * (i + 1) % MOD
    return top * pow(bottom, MOD - 2, MOD) % MOD


print((pow(2, n, MOD) - 1 - comb(n, a) - comb(n, b)) % MOD)
```

計算量：O(a + b + log n)

## 間違えやすいところ

- 最後の引き算でマイナスになっても、Python の `%` は 0 以上にしてくれます。

## 覚えておきたいこと

`C(n, r)` は、**r が小さければ** r 回の掛け算で求まる。
