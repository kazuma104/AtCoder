# ABC457 E - Crossing Table Cloth

[問題ページ](https://atcoder.jp/contests/abc457/tasks/abc457_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左はしが S で一番長い布と、右はしが T で一番長い布**

## 問題の要約

1 列の N マスと、M 枚の布 [L_i, R_i] があります。Q 個のクエリごとに、ちょうど 2 枚の布を選んで、マス S〜T だけをぴったりおおえるかを答えてください。

- N, M, Q ≤ 2×10^5

## 考え方

はみ出してはいけないので、使える布は [S, T] の中に入るものだけです。

- マス S をおおうには、**左はしが S** の布が必要
- マス T をおおうには、**右はしが T** の布が必要

### [S, T] とちょうど同じ布がない場合

2枚は、「左はしが S の布」と「右はしが T の布」になります。どちらも、T（S）をこえない中で、**できるだけ長い**ものを選びます。すき間がなければ（右の布の左はし ≤ 左の布の右はし + 1）、Yes です。

### ある場合

その布を使えば、もう1枚は、[S, T] に**入っていれば何でもよい**です。つまり、[S, T] に入る布が 2 枚以上あれば、Yes です（ほかの2枚でできる場合も、これに含まれる）。

[S, T] に入る布の枚数は、クエリを T の小さい順に並べ、右はしが T 以下の布の左はしを **BIT** に加えていけば、数えられます。

## 小さい例で確認

入力
```text
6 4
1 3
4 6
1 6
2 4
4
1 6
2 6
2 4
1 3
```

出力
```text
Yes
Yes
No
No
```

(2, 6) は、[2, 4] と [4, 6] です。

## コード

```python
import sys
from bisect import bisect_left, bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    L, R = data[2:2 + 2 * M:2], data[3:3 + 2 * M:2]
    q = 2 + 2 * M
    Q = data[q]
    S, T = data[q + 1::2], data[q + 2::2]
    from_left = [[] for _ in range(N + 1)]  # 左はしごとの、右はし
    from_right = [[] for _ in range(N + 1)]  # 右はしごとの、左はし
    for l, r in zip(L, R):
        from_right[r].append(l)
    for r in range(1, N + 1):  # r の小さい順なので、from_left は小さい順に並ぶ
        for l in from_right[r]:
            from_left[l].append(r)
        from_right[r].sort()
    ask = [[] for _ in range(N + 1)]
    for i in range(Q):
        ask[T[i]].append(i)
    ans = ["No"] * Q
    bit = [0] * (N + 1)
    total = 0
    for t in range(1, N + 1):
        for l in from_right[t]:
            total += 1
            while l <= N:
                bit[l] += 1
                l += l & -l
        for i in ask[t]:
            s = S[i]
            a, b = from_left[s], from_right[t]
            x = bisect_right(a, t) - 1
            y = bisect_left(b, s)
            if x < 0 or y == len(b):
                continue
            if a[x] == t:  # ちょうど同じ布がある
                n = total
                k = s - 1
                while k:
                    n -= bit[k]
                    k &= k - 1
                if n >= 2:
                    ans[i] = "Yes"
            elif b[y] <= a[x] + 1:
                ans[i] = "Yes"
    print("\n".join(ans))


main()
```

計算量：O((N + M + Q) log N)

## 間違えやすいところ

- 「ちょうど 2 枚」なので、同じ布を1枚だけ使うのはだめです。

## 覚えておきたいこと

ぴったりおおう問題は、**はしをおおう布がどれか**を考え、一番長いものを選ぶ。
