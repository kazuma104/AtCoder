# ABC265 D - Iroha and Haiku (New ABC Edition)

[問題ページ](https://atcoder.jp/contests/abc265/tasks/abc265_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：累積和を集合に入れて探す**

## 問題の要約

数列 A の中に、続けて並ぶ3つの区間で、合計がそれぞれ P, Q, R になる所があるか判定してください。

- N ≤ 2×10^5、A_i ≥ 1

## 考え方

累積和 `S_0 = 0, S_1, …, S_N` を作ります。区間 x〜y−1 の合計は `S_y − S_x` です。

3つの条件は、ある x に対して、

```
S_y = S_x + P
S_z = S_x + P + Q
S_w = S_x + P + Q + R
```

となる y, z, w があることです。A は全部プラスなので、S は必ず大きくなっていき、x < y < z < w も自動的に成り立ちます。

だから、累積和を**集合（set）**に入れておき、全部の x について3つの値が集合にあるかを調べます。

## 小さい例で確認

入力
```text
5 3 4 2
1 2 4 2 9
```

出力
```text
Yes
```

1+2, 4, 2 です。

## コード

```python
N, P, Q, R = map(int, input().split())
A = list(map(int, input().split()))
S = [0]
for a in A:
    S.append(S[-1] + a)
exist = set(S)
ok = any(s + P in exist and s + P + Q in exist and s + P + Q + R in exist for s in S)
print("Yes" if ok else "No")
```

計算量：O(N)

## 間違えやすいところ

- リストに対して `in` を使うと、毎回全部を調べるので間に合いません。集合を使います。

## 覚えておきたいこと

「合計がちょうど P の区間」は、**累積和 S_x + P があるか**を集合で調べる。
