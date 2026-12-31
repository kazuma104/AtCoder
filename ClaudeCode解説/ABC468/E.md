# ABC468 E - Sum of Average

[問題ページ](https://atcoder.jp/contests/abc468/tasks/abc468_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長さごとに、合計をまとめて求める**

## 問題の要約

数列 A の、全部の続いた部分 (l, r) について、平均を足した値を、998244353 で割った余りの形で求めてください。

- N ≤ 5×10^5

## 考え方

平均は `合計 ÷ 長さ` なので、**長さごと**にまとめます。長さ L の部分の「合計の合計」を T_L とすれば、答えは `Σ T_L ÷ L` です。

### T_L を求める

累積和を `P_i = A_1 + … + A_i` とします。長さ L の部分の合計は `P_{i+L} − P_i`（i = 0〜N − L）です。全部足すと、

```
T_L = （P_L 〜 P_N の合計） − （P_0 〜 P_{N−L} の合計）
```

累積和の、もう1つの累積和を作っておけば、すぐに求まります。

1 〜 N の逆数（割り算の代わりに掛ける数）は、`inv[i] = −(MOD ÷ i) × inv[MOD mod i]` で、順に計算できます。

## 小さい例で確認

入力
```text
2
1 2
```

出力
```text
499122181
```

1 + 2 + 3/2 = 9/2 です。

## コード

```python
def main():
    MOD = 998244353
    N = int(input())
    A = list(map(int, input().split()))
    double = [0, 0]  # P_0 から順に足した合計
    s = 0
    for a in A:
        s = (s + a) % MOD
        double.append((double[-1] + s) % MOD)
    inverse = [0, 1] + [0] * N
    ans = 0
    whole = double[N + 1]
    for L in range(1, N + 1):
        if L > 1:
            inverse[L] = -(MOD // L) * inverse[MOD % L] % MOD
        t = whole - double[L] - double[N - L + 1]
        ans += t * inverse[L] % MOD
    print(ans % MOD)


main()
```

計算量：O(N)

## 間違えやすいところ

- 平均は、分数のまま足します。整数の割り算をしてはいけません。

## 覚えておきたいこと

「長さで割る」合計は、**長さごとにまとめる**。区間の和の合計は、累積和の累積和。
