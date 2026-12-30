# ABC480 E - Product-Bounded Arithmetic Sequences

[問題ページ](https://atcoder.jp/contests/abc480/tasks/abc480_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長さと最初の数を決めて、差の最大を二分探索**

## 問題の要約

正の整数の等差数列（長さ 3 以上、差は 1 以上）で、全部の積が N 以下のものの個数を求めてください。

- N ≤ 10^18

## 考え方

長さ n と、最初の数 a を決めます。差 d が大きいほど積は大きいので、使える d の最大を**二分探索**すれば、それが個数です。

### 調べる量

- 積は `a^n` より大きいので、`a < N^{1/n}`。n = 3 なら 10^6 以下、n = 4 なら 3 万以下
- 長さは、`1 × 2 × … × n ≤ N` なので、19 以下

だから、(n, a) の組は 100 万くらいです。

a が増えると、使える d の最大は減っていきます。前の答えを上限として探せば、大きすぎる数を計算しなくて済みます。最初の上限は、`1 × d × 2d ≤ N` から、`√(N ÷ 2)` です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
15
```

出力
```text
2
```

(1, 2, 3) の積が 6、(1, 3, 5) の積が 15 です。

## コード

```python
from math import isqrt


def main():
    N = int(input())
    ans = 0
    first = isqrt(N // 2) + 1
    for n in range(3, 21):
        high = first  # d = high は、使えないか分からない上限
        a = 1
        while True:
            low = 0
            high += 1
            while high - low > 1:
                d = (low + high) // 2
                product = 1
                x = a
                for _ in range(n):
                    product *= x
                    if product > N:
                        break
                    x += d
                if product <= N:
                    low = d
                else:
                    high = d
            if low == 0:
                break
            ans += low
            high = low
            a += 1
    print(ans)


main()
```

計算量：O(N^{1/3} log N)

## 間違えやすいところ

- 差は 1 以上なので、同じ数が並ぶものは数えません。

## 覚えておきたいこと

積の上限がある数え上げは、**長さと最初の数を決めれば、少ない**。残りは二分探索。
