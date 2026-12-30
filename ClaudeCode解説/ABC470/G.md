# ABC470 G - ΣШX

[問題ページ](https://atcoder.jp/contests/abc470/tasks/abc470_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左はしを動かし、mex の同じ範囲をまとめて直す**

## 問題の要約

数列 A の、全部の続いた部分 (l, r) について、mex（含まれない最小の 0 以上の整数）を合計してください。

- N ≤ 3×10^5

## 考え方

左はし l を決めて、`f(r) = mex(A_l 〜 A_r)` を考えます。r が増えると、f は減りません。だから、f は「**同じ値が続く範囲**」に分かれ、値ごとに範囲は1つです。

### l を 1 進める

A_l = a がなくなります。次に a が出てくる場所を n とすると、`r < n` の範囲には、もう a がありません。だから、

- `r < n` で、`f(r) > a` だった所は、全部 **a** になる
- ほかは変わらない

値が a より大きい範囲を、小さい順に取り出し、n の手前までを a の範囲にまとめます。

取り出した範囲は、なくなるか、最後の1つだけが短くなって残ります。新しい範囲は1回に1つしかできないので、全部で O(N) 回です。

### 次の範囲を見つける

「a より大きい値で、範囲があるもの」の最小は、値にしるしを付け、60 個ずつまとめた整数の木で、速く見つけます。

合計 Σ f(r) をいつも持っておき、l ごとに答えに足します。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
0 1 0
```

出力
```text
8
```

(0) 1、(0,1) 2、(0,1,0) 2、(1) 0、(1,0) 2、(0) 1 で、合計は 8 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:]
    follow = [N] * N  # 次に同じ値が出てくる場所
    last = [N] * (N + 2)
    for i in range(N - 1, -1, -1):
        follow[i] = last[A[i]]
        last[A[i]] = i
    begin = [0] * (N + 2)  # 値ごとの範囲
    end = [-1] * (N + 2)
    levels = []
    k = N + 2
    while True:
        k = k // 60 + 1
        levels.append([0] * k)
        if k == 1:
            break

    def flip(i):  # 値 i のしるしを逆にする
        for level in levels:
            i, r = i // 60, i % 60
            old = level[i]
            level[i] = old ^ (1 << r)
            if old != 0 and level[i] != 0:
                return

    def after(i):  # i より大きい、最小のしるし（なければ -1）
        for h in range(len(levels)):
            i, r = i // 60, i % 60
            x = levels[h][i] >> r >> 1
            if x:
                i = i * 60 + r + (x & -x).bit_length()
                while h:
                    h -= 1
                    x = levels[h][i]
                    i = i * 60 + (x & -x).bit_length() - 1
                return i
        return -1

    # l = 0 のときの範囲
    seen = [False] * (N + 2)
    m = 0
    total = 0
    for r in range(N):
        seen[A[r]] = True
        while seen[m]:
            m += 1
        total += m
        if end[m] < 0:
            begin[m] = r
            flip(m)
        end[m] = r
    ans = 0
    for l in range(N):
        ans += total
        # r = l を取り除く（一番小さい値の範囲の先頭にある）
        v = 0 if levels[0][0] & 1 else after(0)
        total -= v
        begin[v] += 1
        if begin[v] > end[v]:
            flip(v)
        a, n = A[l], follow[l]
        low = high = -1
        v = after(a)
        while v >= 0:
            s, e = begin[v], end[v]
            if s >= n:
                break
            if low < 0:
                low = s
            if e >= n:
                high = n - 1
                total -= (v - a) * (n - s)
                begin[v] = n
                break
            high = e
            total -= (v - a) * (e - s + 1)
            flip(v)
            v = after(v)
        if low >= 0:
            if levels[0][a // 60] >> (a % 60) & 1:
                end[a] = high
            else:
                begin[a], end[a] = low, high
                flip(a)
    print(ans)


main()
```

計算量：O(N)（ほぼ）

## 間違えやすいところ

- n より右の範囲は、前のまま残ります。全部を a にしてはいけません。

## 覚えておきたいこと

区間の mex の合計は、**左はしを動かし、同じ値の範囲をまとめて**直す。範囲の個数は、少しずつしか増えない。
