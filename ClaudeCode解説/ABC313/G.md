# ABC313 G - Redistribution of Piles

[問題ページ](https://atcoder.jp/contests/abc313/tasks/abc313_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：形は、減らした回数で決まる**

## 問題の要約

N 枚の皿に石が a_i 個ずつあります。「石のある皿全部から1個ずつ袋に取る」「袋に N 個以上あれば、全部の皿に1個ずつ載せる」を好きな順に行います。最後の並びは何通りありえますか（998244353 で割った余り）。

- N ≤ 2×10^5、a_i ≤ 10^9

## 考え方

### 順番を整理する

「取る」を k 回行ってから、「載せる」を j 回行う、という順番だけを考えれば十分です。並びは、

```
b_i = max(a_i − k, 0) + j
```

です。取った石は `S(k) = Σ min(a_i, k)` 個なので、j は `0 〜 S(k) ÷ N`（切り捨て）です。

### 同じ並びを2回数えない

一番小さい a を m とします。k が m 以下の間は、全部の皿が同じだけ減るので、皿同士の差（形）は変わりません。この形で作れる並びは、k = m のときに全部含まれます。

k が m から最大の a まで増えるごとに、形は必ず変わります。だから、答えは、

```
Σ_{k = m}^{max a} ( S(k) ÷ N（切り捨て） + 1 )
```

です。

### 速く計算する

a を並べ替えて、隣同士の a の間で考えると、S(k) は k の1次式です。`Σ (傾き × k + 切片) ÷ N（切り捨て）` は、**floor_sum** という、ユークリッドの互除法のような方法で O(log N) で計算できます。

## 小さい例で確認

入力
```text
5
3 1 4 1 5
```

出力
```text
13
```

k = 1〜5 で、S は 5, 8, 11, 13, 14、個数は 2, 2, 3, 3, 3 … で 13 通りです。

## コード

```python
def floor_sum(n, m, a, b):  # Σ_{i=0}^{n-1} (a * i + b) // m
    ans = 0
    while True:
        ans += (n - 1) * n // 2 * (a // m) + n * (b // m)
        a %= m
        b %= m
        top = a * n + b
        if top < m:
            return ans
        n, b = divmod(top, m)
        m, a = a, m


def main():
    N = int(input())
    A = sorted(map(int, input().split()))
    ans = 0
    small = 0  # k 以下の a の合計
    for i in range(N - 1):
        small += A[i]
        length = A[i + 1] - A[i]
        if length:
            slope = N - 1 - i
            # k = A[i] 〜 A[i+1] - 1 について S(k) = small + slope * k
            ans += floor_sum(length, N, slope, small + slope * A[i]) + length
    ans += sum(A) // N + 1  # k = 最大の a
    print(ans % 998244353)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 途中で「載せる」を行っても、上の順番で作れない並びは出てきません。

## 覚えておきたいこと

操作の順番が自由なら、**標準の順番**を決めて、重なりなく数える。
