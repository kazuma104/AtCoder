# ABC449 E - A += v

[問題ページ](https://atcoder.jp/contests/abc449/tasks/abc449_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：回数の少ない数が、番号順に1回ずつ加わる**

## 問題の要約

1〜M の数列 A に、「出てくる回数が一番少ない数（同じなら小さい数）を後ろに加える」を、とても多くの回数行います。X_i 番目の数を答えてください（Q 個）。

- N, M ≤ 5×10^5、X_i ≤ 10^18

## 考え方

操作は、「回数が c の数を、番号の小さい順に全部 c + 1 にする」という**段階**に分けられます。

段階 c（c = 0, 1, 2, …）で加わるのは、「もとの回数が c 以下」の数全部です（それより少なかった数も、前の段階で c になっている）。番号の小さい順に、1回ずつ加わります。

もとの回数が c 以下の数の個数を `s_c` とすると、段階 c の長さは s_c です。

### クエリ

X が N 以下なら、もとの A_X です。そうでなければ、

1. s_c の**累積和**から、どの段階の何番目かを求める
2. 「もとの回数が c 以下の数の中で、k 番目に小さい番号」を求める

クエリを X の小さい順に並べておけば、1 は、段階を順に進めるだけです。2 は、数を回数の少ない順に **BIT** に加えていけば、BIT の上の二分探索で求まります。全部の数が入った後（最大の回数より後の段階）は、1〜M のくり返しです。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 3
1 1 3 1
4
4
5
6
9
```

出力
```text
1
2
2
3
```

段階 0 で 2、段階 1 で 2, 3、段階 2 で 2, 3、その後は 1, 2, 3 のくり返しです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A = data[2:2 + N]
    Q = data[2 + N]
    count = [0] * (M + 1)
    for a in A:
        count[a] += 1
    top = max(count)
    s = [0] * (top + 1)
    for v in range(1, M + 1):
        s[count[v]] += 1
    total = []  # total[c] = 段階 c が終わるまでに加わる個数
    t = 0
    for c in range(top):
        if c > 0:
            s[c] += s[c - 1]
        t += s[c]
        total.append(t)
    ans = [0] * Q
    ask = []  # (加わった順番) * Q + (クエリの番号)
    for q in range(Q):
        x = data[3 + N + q]
        if x <= N:
            ans[q] = A[x - 1]
            continue
        x -= N
        if x > t:
            ans[q] = (x - t - 1) % M + 1
            continue
        ask.append(x * Q + q)
    bit = [0] * (M + 1)
    big = 1 << M.bit_length()
    BIG = M + 1
    order = sorted([count[v] * BIG + v for v in range(1, M + 1)])  # 回数の少ない順
    i = c = 0
    for x in sorted(ask):
        x, q = divmod(x, Q)
        while total[c] < x:  # 段階 c を求める
            c += 1
        k = x - (total[c - 1] if c > 0 else 0)
        while i < M and order[i] < (c + 1) * BIG:
            v = order[i] % BIG
            i += 1
            while v <= M:
                bit[v] += 1
                v += v & -v
        pos = 0
        step = big
        while step:
            p = pos + step
            if p <= M and bit[p] < k:
                pos = p
                k -= bit[p]
            step >>= 1
        ans[q] = pos + 1
    print("\n".join(map(str, ans)))


main()
```

計算量：O(N + M log M + Q log(N M))

## 間違えやすいところ

- どの段階も、番号の小さい順に始まります。前の段階で加わった順番ではありません。

## 覚えておきたいこと

「一番少ないものを増やす」操作は、**同じ高さになるまでの段階**に分けて考える。
