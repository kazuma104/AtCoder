# ABC129 F - Takahashi's Basics in Education and Learning

[問題ページ](https://atcoder.jp/contests/abc129/tasks/abc129_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行列のべき乗**

## 問題の要約

初項 A、公差 B、長さ L の数列を、10進数でそのままつなげた数を、M で割った余りを求めてください。

- L, A, B < 10^18、M ≤ 10^9

## 考え方

### 1つつなげる操作

今の数を x、次につなげる数を s とします。s が d 桁なら、

```
x → x × 10^d + s
s → s + B
```

項は最大 10^18 個あるので、1つずつはできません。

### 同じ桁数をまとめる

桁数 d が同じ項では、同じ操作を繰り返します。この操作は (x, s, 1) に**行列**を掛けることで表せます。

```
[x']   [10^d 1 0] [x]
[s'] = [ 0   1 B] [s]
[1 ]   [ 0   0 1] [1]
```

同じ操作を c 回繰り返すのは、行列の c 乗です。「2乗を繰り返す」方法を使えば、約60回の掛け算で計算できます。

桁数は最大18種類です。桁数ごとに、項の個数を割り算で求めます。

## 小さい例で確認

入力
```text
5 3 4 10007
```

出力
```text
5563
```

3, 7, 11, 15, 19 をつなげた 37111519 を 10007 で割ると、余りは 5563 です。

## コード

```python
L, A, B, M = map(int, input().split())


def multiply(P, Q):
    return [
        [sum(P[i][k] * Q[k][j] for k in range(3)) % M for j in range(3)]
        for i in range(3)
    ]


def power(P, n):
    result = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    while n > 0:
        if n % 2 == 1:
            result = multiply(result, P)
        P = multiply(P, P)
        n //= 2
    return result


def terms_below(limit):
    # limit 未満の項の個数
    if limit <= A:
        return 0
    return min(L, (limit - 1 - A) // B + 1)


x, s = 0, A
for d in range(1, 19):
    count = terms_below(10**d) - terms_below(10**(d - 1))  # d 桁の項の個数
    if count > 0:
        P = power([[10**d % M, 1, 0], [0, 1, B % M], [0, 0, 1]], count)
        x, s = (
            (P[0][0] * x + P[0][1] * s + P[0][2]) % M,
            (P[1][1] * s + P[1][2]) % M,
        )
print(x)
```

計算量：O(18 × log L)

## 間違えやすいところ

- 項の個数を数えるときは、余りではなく本当の値で計算します。

## 覚えておきたいこと

同じ操作をとても多く繰り返すときは、**行列のべき乗**。
