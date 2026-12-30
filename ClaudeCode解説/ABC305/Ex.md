# ABC305 Ex - Shojin

[問題ページ](https://atcoder.jp/contests/abc305/tasks/abc305_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1日の長さは27以下、日数には罰金を付ける**

## 問題の要約

N 問の問題を、続いた区間に分けて何日かで解きます。1日の中では、好きな順番に解けます。疲労度 x は、問題 (A, B) を解くと `A x + B` になります（1日の初めは 0）。1日の終わりの疲労度の合計を X 以下にするとき、最小の日数 D と、D 日のときの合計の最小値 M を求めてください。

- N ≤ 2×10^5、X ≤ 10^8、B の合計 ≤ X

## 考え方

### 1日の中の順番

i の次に j を解く場合と、逆の場合をくらべると、`B_i ÷ (A_i − 1)` の**小さい順**に解くのが最善と分かります。

### A = 1 の問題は取り除ける

A = 1 の問題は最後に解けばよく、疲労度が B 増えるだけです。どの日に入れても同じなので、先に X から引いて取り除きます。

残りは全部 A ≥ 2 です。1問ごとに疲労度が2倍以上になるので、X ≤ 10^8 では、**1日に解けるのは27問くらいまで**です。だから、区間の費用を全部計算しておけます。

### 日数を決めた最小値

K 日のときの合計の最小値を f(K) とすると、K が増えるほど小さくなり、減り方もだんだん小さくなります（凸）。

そこで、「1日ごとに罰金 λ を払う」として、合計 + λ × 日数 を最小にします（**ラグランジュ緩和**、エイリアン DP）。日数を覚える必要がないので、簡単な DP で済みます。λ が大きいほど、日数は少なくなります。

合計が X 以下になる最大の λ を二分探索します。そのときの日数を K、合計を F とすると、K より日数を1日減らすごとに、合計は `λ + 1` ずつ増えるので（X をこえるところまで）、

```
D = K − (X − F) ÷ (λ + 1)（切り捨て）
```

と求まります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 100
2 2
3 4
5 7
```

出力
```text
1 52
```

1日で全部解きます。B ÷ (A−1) は 2, 2, 1.75 なので、3番目から解きます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    X = data[1]
    limit = X
    problems = []
    base = 0
    for a, b in zip(data[2::2], data[3::2]):
        if a == 1:
            base += b
        else:
            problems.append((a, b))
    limit -= base
    N = len(problems)
    if N == 0:
        print(1, base)
        return
    A = [a for a, b in problems]
    B = [b for a, b in problems]
    # costs[r] = [区間 [r-1, r), [r-2, r), ... の費用]
    costs = [[] for _ in range(N + 1)]
    for r in range(1, N + 1):
        order_a, order_b = [], []  # B / (A - 1) の小さい順
        row = costs[r]
        l = r - 1
        while l >= 0:
            a, b = A[l], B[l]
            i = 0
            x = 0
            m = len(order_a)
            while i < m and order_b[i] * (a - 1) < b * (order_a[i] - 1):
                x = x * order_a[i] + order_b[i]
                i += 1
            order_a.insert(i, a)
            order_b.insert(i, b)
            while i <= m:
                x = x * order_a[i] + order_b[i]
                i += 1
            if x > limit:
                break
            row.append(x)
            l -= 1

    SHIFT = 1 << 18  # (合計) * SHIFT + (日数) を 1 つの数で表す

    def solve(penalty):
        dp = [0] * (N + 1)
        extra = penalty * SHIFT + 1
        for r in range(1, N + 1):
            best = 1 << 62
            l = r - 1
            for c in costs[r]:
                t = dp[l] + c * SHIFT
                if t < best:
                    best = t
                l -= 1
            dp[r] = best + extra
        days = dp[N] % SHIFT
        return days, dp[N] // SHIFT - penalty * days

    low, high = 0, limit + 2
    best = solve(0)
    while high - low > 1:
        mid = (low + high) // 2
        result = solve(mid)
        if result[1] <= limit:
            low = mid
            best = result
        else:
            high = mid
    days, total = best
    k = (limit - total) // (low + 1) if low <= limit else 0
    k = min(k, days - 1)
    print(days - k, total + k * (low + 1) + base)


main()
```

計算量：O(N log X × log X)

## 間違えやすいところ

- 同じ値なら日数が少ない方を選ぶようにします（日数を下の桁に入れてある）。

## 覚えておきたいこと

「ちょうど K 個に分ける」最小化で、減り方がだんだん小さくなるなら、**1個ごとの罰金**を二分探索する。
