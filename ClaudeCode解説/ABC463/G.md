# ABC463 G - Random Walk Distance

[問題ページ](https://atcoder.jp/contests/abc463/tasks/abc463_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二項係数の累積和を、近い所から順に計算**

## 問題の要約

0 から始めて、N 回、+1 か −1 を半々で動きます。最後の場所と X の距離の平均を、998244353 で割った余りの形で求めてください（テストケースは T 個）。

- T, N, |X| ≤ 2×10^5

## 考え方

### 式を直す

+1 が k 回なら、最後の場所は `2k − N` です。`c = N + X` とすると、距離は `|2k − c|` です。

絶対値がなければ、平均は −X です。`2k < c` のところだけ符号を直すと、

```
Σ_k |2k − c| C(N, k) = −X × 2^N + 2 Σ_{k ≤ m} (c − 2k) C(N, k)
```

（m は `2k < c` となる最大の k）。`k C(N, k) = N C(N − 1, k − 1)` と、`C(N, k) = C(N − 1, k) + C(N − 1, k − 1)` を使うと、必要なのは、累積和

```
P(n, m) = C(n, 0) + C(n, 1) + … + C(n, m)
```

の、`P(N − 1, m − 1)` だけになります。

### 累積和を動かす

`P(n, m)` は、隣の値からすぐに計算できます。

- `P(n, m + 1) = P(n, m) + C(n, m + 1)`
- `P(n + 1, m) = 2 P(n, m) − C(n, m)`

だから、全部のテストケースの (n, m) を、**近い順に回れる**ように並べ替えます（m を幅 B の帯に分け、帯ごとに n を増やしたり減らしたりする。**Mo の方法**）。動く回数は、全部で `N √T` 回くらいです。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
1 0
2 1
3 -5
```

出力
```text
1
499122178
5
```

2つ目は、−2, 0, 0, 2 から 1 までの距離の平均で (3 + 1 + 1 + 1)/4 = 3/2 です。

## コード

```python
import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    T = data[0]
    S = 200005
    fact = [1] * S
    for i in range(1, S):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * S
    inv[-1] = pow(fact[-1], -1, MOD)
    for i in range(S - 1, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    half = (MOD + 1) // 2
    down = [1] * S  # 1 / 2^n
    for i in range(1, S):
        down[i] = down[i - 1] * half % MOD
    B = 500
    ans = [0] * T
    order = []
    for q in range(T):
        N, X = data[1 + 2 * q], data[2 + 2 * q]
        if abs(X) >= N:
            ans[q] = abs(X)
            continue
        n, m = N - 1, (N + X + 1) // 2 - 2
        # 帯、n（帯ごとに逆の向き）、番号の順
        k = (m + 1) // B
        order.append((k << 18 | (n if k % 2 == 0 else 200005 - n)) << 18 | q)
    order.sort()
    n, m, p = 0, -1, 0  # p = P(n, m)
    for x in order:
        q = x & 262143
        N, X = data[1 + 2 * q], data[2 + 2 * q]
        nn, mm = N - 1, (N + X + 1) // 2 - 2
        while n < nn:
            if 0 <= m <= n:
                p = (2 * p - fact[n] * inv[m] % 998244353 * inv[n - m]) % 998244353
            else:
                p = 2 * p % 998244353
            n += 1
        while n > nn:
            n -= 1
            if 0 <= m <= n:
                p = (p + fact[n] * inv[m] % 998244353 * inv[n - m]) % 998244353
            p = (p >> 1) if p & 1 == 0 else (p + 998244353) >> 1
        while m < mm:
            m += 1
            if m <= n:
                p = (p + fact[n] * inv[m] % 998244353 * inv[n - m]) % 998244353
        while m > mm:
            if m <= n:
                p = (p - fact[n] * inv[m] % 998244353 * inv[n - m]) % 998244353
            m -= 1
        # P(N, m+1) = 2 P(N-1, m) + C(N-1, m+1)
        whole = 2 * p + fact[n] * inv[m + 1] % MOD * inv[n - m - 1]
        total = ((N + X) * (whole % MOD) - 2 * N * p) % MOD
        ans[q] = (2 * total * down[N] - X) % MOD
    print("\n".join(map(str, ans)))


main()
```

計算量：O(N √T)

## 間違えやすいところ

- |X| が N 以上なら、いつも同じ側にいるので、答えは |X| です。

## 覚えておきたいこと

隣の値から O(1) で動ける2変数の値は、質問を並べ替えて**まとめて回る**（Mo の方法）。
