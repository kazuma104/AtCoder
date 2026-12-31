# ABC480 G - Zonal Score Minimization

[問題ページ](https://atcoder.jp/contests/abc480/tasks/abc480_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：区切りの場所ごとのコストを、区間に足して持つ**

## 問題の要約

数列 A を、長さ 2 以上の続いた部分に分けます。それぞれの部分の「最大 − 最小」の合計の、最小を求めてください。

- N ≤ 2×10^5

## 考え方

`dp[i]` = 最初の i 個を分けたときの最小、とすると、

```
dp[i] = min_{j ≤ i−2} （ dp[j] + max(A_{j+1..i}) − min(A_{j+1..i}) ）
```

j ごとの `dp[j] + max − min` を、**セグメント木**で持ち、i を進めながら直します。

### i を 1 進めたとき

最大について考えます。A_i より小さい最大を持つ j の範囲では、最大が A_i に変わります。同じ最大を持つ j は続いた範囲なので、「最大が同じ範囲」を**スタック**で持っておけば、スタックから取り出した範囲ごとに、`A_i − （前の最大）` を足せばよいです。

1つの i で取り出す範囲は多いこともありますが、入れるのは1回に1つなので、全部で N 回以下です。最小についても同じです。

### j を使えるようにする

長さ 2 以上なので、j は i = j + 2 から使えます。最初はとても大きい数を足しておき、使えるようになったら引きます。

必要なのは「範囲に足す」と「全体の最小」だけなので、足した数を下へ伝えない、簡単なセグメント木で済みます。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5
1 2 9 8 5
```

出力
```text
5
```

(1, 2) と (9, 8, 5) で 1 + 4 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:]
    BIG = 1 << 50
    size = 1 << N.bit_length()
    low = [2 * BIG] * (2 * size)  # 部分の最小（自分に足した数も入れる）
    plus = [0] * size

    def point(i, x):  # 場所 i に x を足す
        v = i + size
        low[v] += x
        v >>= 1
        while v:
            a, b = low[2 * v], low[2 * v + 1]
            low[v] = (a if a < b else b) + plus[v]
            v >>= 1

    def add(l, r, x):  # l 〜 r - 1 に x を足す
        if r - l == 1:
            point(l, x)
            return
        l += size
        r += size
        a, b = l, r - 1
        while l < r:
            if l & 1:
                low[l] += x
                if l < size:
                    plus[l] += x
                l += 1
            if r & 1:
                r -= 1
                low[r] += x
                if r < size:
                    plus[r] += x
            l >>= 1
            r >>= 1
        a >>= 1
        b >>= 1
        while a:
            x, y = low[2 * a], low[2 * a + 1]
            low[a] = (x if x < y else y) + plus[a]
            if a != b:
                x, y = low[2 * b], low[2 * b + 1]
                low[b] = (x if x < y else y) + plus[b]
            a >>= 1
            b >>= 1

    dp = 0  # dp[i]
    # 範囲の始まりと値のスタック（最大は下から大きい順、最小は小さい順）
    big_at, big = [], []
    small_at, small = [], []
    for i in range(N):  # A[i] を加え、dp[i + 1] を求める
        x = A[i]
        point(i, dp - BIG)  # j = i を入れる（まだ使えない）
        if i > 0:
            point(i - 1, -BIG)  # j = i - 1 を使えるようにする
        end = i
        while big and big[-1] <= x:
            s, y = big_at.pop(), big.pop()
            if x > y:
                add(s, end, x - y)
            end = s
        big_at.append(end)
        big.append(x)
        end = i
        while small and small[-1] >= x:
            s, y = small_at.pop(), small.pop()
            if x < y:
                add(s, end, y - x)
            end = s
        small_at.append(end)
        small.append(x)
        dp = low[1]
        if dp > BIG // 2:
            dp = BIG
    print(dp)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 新しく入れた j = i の最大と最小は、どちらも A_i なので、差は 0 です。

## 覚えておきたいこと

区切りの DP で「区間の最大・最小」が出てきたら、**スタックで同じ値の範囲を持ち、セグメント木に差を足す**。
