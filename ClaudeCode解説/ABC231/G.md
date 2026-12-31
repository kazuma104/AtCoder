# ABC231 G - Balls in Boxes

[問題ページ](https://atcoder.jp/contests/abc231/tasks/abc231_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：期待値を基本対称式で**

## 問題の要約

N 個の箱に A_i 個のボールがあります。ランダムに選んだ箱に1個加えることを K 回行います。最後の個数の積の期待値を求めてください（mod 998244353）。

- N ≤ 1000、K ≤ 10^9

## 考え方

箱 i に加えた数を X_i とすると、求めるのは `Π (A_i + X_i)` の期待値です。

### 展開する

積を展開すると、「それぞれの箱について、A_i か X_i を選んで掛けたもの」の合計になります。

X を m 個の箱から選んだとき、`X_1 × X_2 × ... × X_m` の期待値は、どの m 個でも同じです。これは、「K 回の中から、箱 1 に入った回、箱 2 に入った回、… を1つずつ選ぶ方法」の個数なので、

```
K × (K−1) × ... × (K−m+1) ÷ N^m
```

です（選んだ m 回が、それぞれ決まった箱に入る確率が `1/N^m`）。

### A の方

「A を N−m 個選んで掛けたもの」の合計は、`(A_1 + x)(A_2 + x)…(A_N + x)` を展開したときの `x^m` の係数です。これは1つずつ掛けていけば O(N²) で求まります。

この2つを m ごとに掛けて足します。

## 小さい例で確認

入力
```text
2 1
1 2
```

出力
```text
499122180
```

(2,2) か (1,3) で、期待値は (4+3)÷2 = 3.5 です。

## コード

```python
import numpy as np

N, K = map(int, input().split())
A = list(map(int, input().split()))
MOD = 998244353

poly = np.zeros(N + 1, dtype=np.int64)
poly[0] = 1
for a in A:  # (a + x) を掛ける
    new = poly * (a % MOD) % MOD
    new[1:] += poly[:-1]
    poly = new % MOD

inv_n = pow(N, MOD - 2, MOD)
ans = 0
ways = 1  # K(K-1)...(K-m+1) / N^m
for m, c in enumerate(poly.tolist()):
    ans += c * ways
    ways = ways * (K - m) % MOD * inv_n % MOD
print(ans % MOD)
```

計算量：O(N²)

## 間違えやすいところ

- m が K を超えると、`K − m` が 0 になる所を通るので、自動的に 0 になります。

## 覚えておきたいこと

積の期待値は**展開**して、「何個選んだか」ごとにまとめる。
