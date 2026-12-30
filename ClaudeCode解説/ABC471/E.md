# ABC471 E - Sum of Square of Sum

[問題ページ](https://atcoder.jp/contests/abc471/tasks/abc471_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2乗を開いて、それぞれが何回出てくるかを数える**

## 問題の要約

N 個の整数から K 個を選ぶ全部の方法について、「選んだ数の合計の 2 乗」を足した値を、998244353 で割った余りで求めてください。

- N ≤ 2×10^5

## 考え方

合計の2乗を開くと、

```
（a + b + c + …）² = （a² + b² + …） + 2 （ab + ac + bc + …）
```

全部の選び方で足すとき、

- `A_i²` は、i を選ぶ方法の数、`C(N − 1, K − 1)` 回出てくる
- `A_i A_j`（i < j）は、両方を選ぶ方法の数、`C(N − 2, K − 2)` 回出てくる

`2 Σ A_i A_j` は、`（全部の合計）² − （2乗の合計）` で求まります。

## 小さい例で確認

入力
```text
3 2
1 2 3
```

出力
```text
50
```

3² + 4² + 5² = 50 です。

## コード

```python
MOD = 998244353
N, K = map(int, input().split())
A = list(map(int, input().split()))


def C(n, k):
    if k < 0 or k > n:
        return 0
    up = down = 1
    for i in range(k):
        up = up * (n - i) % MOD
        down = down * (i + 1) % MOD
    return up * pow(down, -1, MOD) % MOD


square = sum(a * a for a in A)
cross = sum(A) ** 2 - square
print((square * C(N - 1, K - 1) + cross * C(N - 2, K - 2)) % MOD)
```

計算量：O(N)

## 間違えやすいところ

- K = 1 のとき、2つの数の積は出てきません（C は 0）。

## 覚えておきたいこと

2乗の合計は、**開いて、1つの項が何回出てくるか**を数える。
