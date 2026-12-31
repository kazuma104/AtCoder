# ABC273 G - Row Column Sums 2

[問題ページ](https://atcoder.jp/contests/abc273/tasks/abc273_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2のマスの重みを直して数える**

## 問題の要約

N×N の 0 以上の整数の行列で、行の合計が R_i、列の合計が C_i（どちらも 0, 1, 2 のどれか）になるものは何通りですか（998244353 で割った余り）。

- N ≤ 5000

## 考え方

R の合計と C の合計が違えば 0 通りです。同じとき、その合計を S とします。R が 2 の行を a 個、C が 2 の列を b 個とします。

### 玉をつなぐ

行 i に R_i 個、列 j に C_j 個の玉があると考えて、行の玉と列の玉を1対1につなぐと、S! 通りです。マス (i, j) の値は、つながった本数です。

同じ行の玉を区別しないことにして `2^a × 2^b` で割ると、値が 0 か 1 だけの行列は、ちょうど1回ずつ数えられます。しかし、値が **2 のマス**が1つあるごとに、**1/2 回**分しか数えられていません。

### 足りない分を足す

2 のマスの重みを `1/2 + 1/2 = 1` にします。「2 のマスをいくつか選んで印を付け、印のマスに重み 1/2 を付け、残りを玉のつなぎ方で数える」と考えると、印が k 個のとき、

```
C(a, k) × C(b, k) × k! × (1/2)^k × (S − 2k)! ÷ (2^(a−k) × 2^(b−k))
```

です。k = 0, 1, 2, … について足せば、答えになります。

## 小さい例で確認

入力
```text
2
2 1
1 2
```

出力
```text
2
```

(1 1 / 0 1) と (0 2 / 1 0) です。

## コード

```python
N = int(input())
R = list(map(int, input().split()))
C = list(map(int, input().split()))
MOD = 998244353
S = sum(R)
if S != sum(C):
    print(0)
else:
    fact = [1] * (S + N + 1)
    for i in range(1, S + N + 1):
        fact[i] = fact[i - 1] * i % MOD
    a, b = R.count(2), C.count(2)
    half = (MOD + 1) // 2

    def comb(n, k):
        return fact[n] * pow(fact[k] * fact[n - k], MOD - 2, MOD) % MOD

    ans = 0
    for k in range(min(a, b) + 1):
        ways = comb(a, k) * comb(b, k) % MOD * fact[k] % MOD
        ans += ways * fact[S - 2 * k] % MOD * pow(half, a + b - k, MOD)
    print(ans % MOD)
```

計算量：O(N log MOD)

## 間違えやすいところ

- 1/2 の個数は、`k + (a − k) + (b − k) = a + b − k` です。

## 覚えておきたいこと

行と列の合計が決まった行列は、**玉を1対1につなぐ数え方**。重みのずれは、印を付けて直す。
