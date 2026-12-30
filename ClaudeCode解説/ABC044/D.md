# ABC044 D - 桁和

[問題ページ](https://atcoder.jp/contests/abc044/tasks/arc060_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：√N で場合分け**

## 問題の要約

f(b, n) を、n を b 進法で書いたときの各桁の和とします。f(b, n) = s となる最小の b（2以上）を求めてください。なければ −1 です。

- n, s ≤ 10^11

## 考え方

### すぐ分かる場合

- s > n：桁の和は n を超えないので、答えは −1
- s = n：n が1桁になる必要があるので、b = n+1

以下、s < n とします。

### b が √n 以下のとき

b を 2 から √n まで順に試し、桁の和を計算します。最大でも約31万個です。

### b が √n より大きいとき

n は b 進法で**ちょうど2桁**になります。上の桁を p、下の桁を q とすると、

```
n = p×b + q、 s = p + q
```

引き算すると `n − s = p × (b−1)` です。p は √n より小さいので、今度は **p を試せばよく**、`b = (n−s) ÷ p + 1` と求まります。

b を小さくしたいので、p は大きい方から試します。求めた b で本当に桁の和が s になるかも確認します。

## 小さい例で確認

入力
```text
10
2
```

出力
```text
2
```

10 は2進法で 1010 で、桁の和は 1+0+1+0 = 2 です。b = 2 が最小です。

## コード

```python
def digit_sum(b, n):
    total = 0
    while n > 0:
        total += n % b
        n //= b
    return total


def solve(n, s):
    if s > n:
        return -1
    if s == n:
        return n + 1
    # b が √n 以下
    b = 2
    while b * b <= n:
        if digit_sum(b, n) == s:
            return b
        b += 1
    # b が √n より大きい → 2桁。上の桁 p を大きい方から試す
    for p in range(b, 0, -1):
        if (n - s) % p == 0:
            base = (n - s) // p + 1
            if base >= 2 and digit_sum(base, n) == s:
                return base
    return -1


n = int(input())
s = int(input())
print(solve(n, s))
```

計算量：O(√n × 桁数)

## 間違えやすいところ

- p から求めた b では、q が b 以上になるなど、正しい桁にならないことがあります。必ず確かめます。
- s = n のとき、答えは n+1 です。b ≤ n では必ず桁の和が n より小さくなります。

## 覚えておきたいこと

大きい数を試せないときは、**√n を境に、別のものを試す**。
