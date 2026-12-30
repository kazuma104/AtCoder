# ABC438 G - Sum of Min

[問題ページ](https://atcoder.jp/contests/abc438/tasks/abc438_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1周分と残りに分け、輪の上の区間の質問にする**

## 問題の要約

長さ N の数列 A と、長さ M の数列 B を、それぞれくり返します。`Σ_{i=0}^{K−1} min(A_{i mod N}, B_{i mod M})` を 998244353 で割った余りを求めてください。

- N, M ≤ 2×10^5、K ≤ 10^18

## 考え方

g = gcd(N, M)、L = N M ÷ g（最小公倍数）とします。L ごとに同じことをくり返すので、`K = 周 × L + 残り` に分けます。

### A の1つの数から見る

A_i と組になるのは、`i, i + N, i + 2N, …` 番目の B です。B の番号を「N ずつ進む」輪に並べると、輪は g 個あり、長さはどれも M ÷ g です。A_i と組になる B は、**輪の上で続いて並んでいます**。

- 1周（L 個）の間：輪の全部が1回ずつ
- 残りの分：i から始まる、続いた「残り ÷ N」個くらい

だから、「輪の上の続いた区間で、`min(A_i, B)` の合計」を求める質問が、A の数ごとに1つか2つあるだけです。

### 質問に答える

`min(A_i, B)` の合計は、「A_i 以下の B の合計」 + 「A_i × （A_i より大きい B の個数）」です。

A_i の小さい順に質問を並べ、B も小さい順に **BIT** に入れていきます（個数の BIT と合計の BIT）。区間が輪の最後をこえるときは、2つに分けます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 3 7
1 4
2 5 3
```

出力
```text
13
```

min は 1, 4, 1, 2, 1, 3, 1 で、合計は 13 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[0], data[1], data[2]
    A = data[3:3 + N]
    B = data[3 + N:]
    MOD = 998244353
    g, y = N, M
    while y:
        g, y = y, g % y
    size = M // g  # 輪の長さ
    rounds, rest = divmod(K, N * size)
    place = [0] * M  # B の番号 -> 輪を並べたときの場所
    p = 0
    for r in range(g):
        i = r
        for _ in range(size):
            place[i] = p
            p += 1
            i = (i + N) % M
    count = [0] * (M + 1)
    total = [0] * (M + 1)

    def prefix(i, a):  # 場所 0 〜 i-1 の、min(a, B) の合計
        n = i
        c = s = 0
        while i:
            c += count[i]
            s += total[i]
            i &= i - 1
        return s + a * (n - c)

    order = sorted(range(M), key=B.__getitem__)
    k = 0
    ans = 0
    for i in sorted(range(N), key=A.__getitem__):
        a = A[i]
        while k < M and B[order[k]] <= a:
            j = order[k]
            k += 1
            b = B[j]
            j = place[j] + 1
            while j <= M:
                count[j] += 1
                total[j] += b
                j += j & -j
        start = place[i % M]
        base = start - start % size  # この輪の始まり
        whole = prefix(base + size, a) - prefix(base, a)
        ans += rounds % MOD * (whole % MOD)
        n = rest // N + (i < rest % N)  # 残りの分の個数
        end = start + n
        if end <= base + size:
            ans += prefix(end, a) - prefix(start, a)
        else:
            ans += whole - prefix(start, a) + prefix(end - size, a)
        ans %= MOD
    print(ans)


main()
```

計算量：O((N + M) log M)

## 間違えやすいところ

- 残りの個数は、i が `残り mod N` より小さいときだけ 1 つ多くなります。

## 覚えておきたいこと

長さの違う2つのくり返しは、**「N ずつ進む輪」に並べ直す**と、組になる相手が続いた区間になる。
