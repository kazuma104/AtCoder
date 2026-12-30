# ABC266 G - Yet Another RGB Sequence

[問題ページ](https://atcoder.jp/contests/abc266/tasks/abc266_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：RGをまとめて、残りのRを入れる場所を数える**

## 問題の要約

R, G, B の文字をそれぞれ決まった個数だけ使った文字列で、"RG" がちょうど K 回出てくるものは何通りですか（998244353 で割った余り）。

- 個数 ≤ 10^6

## 考え方

"RG" を1つの文字 X と考えると、文字は次の4種類です。

- X が K 個、R が `R − K` 個、G が `G − K` 個、B が B 個

条件は「R のすぐ後ろに G が来ない」ことです（来ると RG が増える）。

### 数え方

1. まず R 以外（X, G, B）を並べる：`(G + B)! ÷ (K! (G−K)! B!)` 通り
2. R を間に入れる。R は **G のすぐ前には入れられない**。入れられる場所は、X の前、B の前、一番後ろなので `K + B + 1` か所

`R − K` 個の R を `K + B + 1` か所に分ける方法は、同じ場所に何個入れてもよいので、`C(R + B, R − K)` 通りです。

この2つを掛けたものが答えです。

## 小さい例で確認

入力
```text
2 1 1 1
```

出力
```text
6
```

X, R, B の並べ方が 6 通りです（G は残っていない）。

## コード

```python
R, G, B, K = map(int, input().split())
MOD = 998244353
LIMIT = 2 * 10**6
fact = [1] * (LIMIT + 1)
for i in range(1, LIMIT + 1):
    fact[i] = fact[i - 1] * i % MOD


def inv(x):
    return pow(x, MOD - 2, MOD)


first = fact[G + B] * inv(fact[K] * fact[G - K] * fact[B] % MOD) % MOD
second = fact[R + B] * inv(fact[R - K] * fact[K + B] % MOD) % MOD
print(first * second % MOD)
```

計算量：O(R + G + B)

## 間違えやすいところ

- "R" の後ろに X が来るのは "RRG" なので、問題ありません。

## 覚えておきたいこと

「ちょうど K 回出る」は、**その形を1文字にまとめて**、新しくできないように並べる。
