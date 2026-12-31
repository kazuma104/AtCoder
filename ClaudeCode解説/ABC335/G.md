# ABC335 G - Discrete Logarithm Problems

[問題ページ](https://atcoder.jp/contests/abc335/tasks/abc335_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：位数（元にもどるまでの回数）で判定する**

## 問題の要約

素数 P と、N 個の整数 A_1〜A_N があります。「ある正の整数 k で `A_i^k ≡ A_j (mod P)`」となる組 (i, j) は何個ありますか。

- N ≤ 2×10^5、P ≤ 10^13

## 考え方

### 位数

`a^d ≡ 1` となる最小の正の整数 d を、a の**位数**といいます。d は必ず `P − 1` の約数です。

素数で割った余りの世界では、次のことが知られています。

> a の何乗かで b が作れる ⇔ b の位数が、a の位数の約数である

（位数がちょうど d の数は、どれも同じグループの中にあるため）

### 位数の求め方

`P − 1` を素因数分解します。最初 d = P − 1 として、それぞれの素因数 q について、「`a^{d/q} ≡ 1` なら d を q で割る」を、できる間繰り返します。

N が大きいので、1つずつ累乗を計算すると、`N × 40` 回くらいの累乗になります。そこで、素因数 q ごとに別々に分けて、**半分ずつ分ける**方法で累乗を減らします。

素因数のべき `q_1^{e_1}, q_2^{e_2}, …` のグループを2つに分け、片方に `a` を「もう片方の積」乗したものを渡していきます。最後は、`a` を q_i 以外の全部の積で累乗したものになり、q_i が何回必要かが、q_i 乗を繰り返すだけで分かります。

### 個数

P − 1 の約数は多くても約1万個です。位数 d ごとの個数 `count[d]` を数えておきます。位数 d の数からは、「位数が d の約数であるもの」が全部作れるので、必要なのは「d の約数全部についての個数の合計」です。

これは、素因数 q ごとに、小さい d から順に「d を q で割ったものの個数を足す」と更新していけば求まります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 13
2 3 5
```

出力
```text
5
```

位数は 12, 3, 4 です。2 からは全部、3 と 5 からは自分だけが作れます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, P = data[0], data[1]
    A = data[2:]
    # P - 1 を素因数分解する
    factors = []
    x = P - 1
    q = 2
    while q * q <= x:
        if x % q == 0:
            e = 0
            while x % q == 0:
                x //= q
                e += 1
            factors.append((q, e))
        q += 1
    if x > 1:
        factors.append((x, 1))
    K = len(factors)

    def order(a, l, r):  # 素因数 l 〜 r-1 についての位数
        if a == 1:
            return 1
        if r - l == 1:
            q = factors[l][0]
            d = 1
            while a != 1:
                a = pow(a, q, P)
                d *= q
            return d
        m = (l + r) // 2
        left = right = 1
        for q, e in factors[l:m]:
            left *= q**e
        for q, e in factors[m:r]:
            right *= q**e
        return order(pow(a, right, P), l, m) * order(pow(a, left, P), m, r)

    count = {}
    for a in A:
        d = order(a, 0, K) if K else 1
        count[d] = count.get(d, 0) + 1
    divisors = [1]
    for q, e in factors:
        divisors = [d * q**i for d in divisors for i in range(e + 1)]
    divisors.sort()
    total = {d: count.get(d, 0) for d in divisors}  # 約数全部の個数の合計にする
    for q, _ in factors:
        for d in divisors:
            if d % q == 0:
                total[d] += total[d // q]
    print(sum(c * total[d] for d, c in count.items()))


main()
```

計算量：O(√P + N log P log log P + 約数の個数 × 素因数の個数)

## 間違えやすいところ

- 位数 1 の数（A = 1）は、1 しか作れません。

## 覚えておきたいこと

「何乗かで作れるか」は、**位数の約数の関係**で決まる。
