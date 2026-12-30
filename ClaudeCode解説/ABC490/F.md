# ABC490 F - Circular Lights

[問題ページ](https://atcoder.jp/contests/abc490/tasks/abc490_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：となりとの差を見て、K 個おきの輪ごとに決める**

## 問題の要約

N 個のライトが輪に並んでいて、色は 1〜8 です。1回の操作で、続いた K 個の色を 1 つずつ進めます（8 の次は 1）。A を B にする最小の操作回数を求めてください（できなければ −1）。

- N ≤ 2×10^5

## 考え方

ライト i から始める操作の回数を x_i とします。8 回行うと元にもどるので、0〜7 で考えます。ライト i を進める回数は `x_{i−K+1} + … + x_i` で、これが `D_i = B_i − A_i`（mod 8）になればよいです。

### となりとの差

ライト i と i − 1 の式を引くと、

```
x_i − x_{i−K} = D_i − D_{i−1} （mod 8）
```

となります。`i → i + K` とたどると、輪がいくつか（`g = gcd(N, K)` 個）できます。1つの輪の中では、1か所の値を決めれば、残りは全部決まります。一周して、もとの値にもどらなければ −1 です。

### 輪ごとの選び方

輪ごとに、最初の値 c を 0〜7 から選べます。輪の中の x の合計（コスト）は、c ごとに計算できます。

残りの条件は、**1つのライトの式**だけです（ほかのライトは、差の式から自動的に正しくなる）。続いた K 個の中には、どの輪からも `K ÷ g` 個ずつ入っています。だから、輪の値を c 増やすと、合計は `（K ÷ g） × c` 増えます。

つまり、必要なのは、「c の合計を 8 で割った余り」だけです。余りを状態にした DP（8 × 8 通りを、輪の個数だけ）で、コストの最小を求めます。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 2
1 1 1
2 3 2
```

出力
```text
2
```

ライト 1・2 と、ライト 2・3 を進めます。

## コード

```python
import sys
from math import gcd


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    D = [(b - a) % 8 for a, b in zip(data[2:2 + N], data[2 + N:])]
    g = gcd(N, K)
    x = [0] * N  # 輪の最初の値を 0 としたときの値
    INF = 1 << 60
    dp = [INF] * 8  # c の合計の余りごとの、コストの最小
    dp[0] = 0
    for s in range(g):
        count = [0] * 8  # 輪の中の値の個数
        i = s
        value = 0
        while True:
            x[i] = value
            count[value] += 1
            i += K
            if i >= N:
                i -= N
            value = (value + D[i] - D[i - 1]) % 8
            if i == s:
                break
        if value != 0:
            print(-1)
            return
        new = [INF] * 8
        for c in range(8):
            cost = 0
            for v in range(8):
                cost += count[v] * ((v + c) & 7)
            for r in range(8):
                y = dp[r] + cost
                if y < new[(r + c) & 7]:
                    new[(r + c) & 7] = y
        dp = new
    # ライト K - 1 の式：x[0] + ... + x[K-1] = D[K-1]
    base = sum(x[:K])
    ans = INF
    for r in range(8):
        if (base + K // g * r - D[K - 1]) % 8 == 0:
            ans = min(ans, dp[r])
    print(ans if ans < INF else -1)


main()
```

計算量：O(N + 64 × gcd(N, K))

## 間違えやすいところ

- 差の式だけを満たしても、全部が同じだけずれていることがあります。1つのライトの式も必要です。

## 覚えておきたいこと

「続いた K 個に足す」は、**となりとの差で K 個おきの関係**になる。輪ごとに自由な値が1つ残り、それを DP で決める。
