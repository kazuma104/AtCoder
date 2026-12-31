# ABC440 F - Egoism

[問題ページ](https://atcoder.jp/contests/abc440/tasks/abc440_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2倍にできるのは、大きい方から。だめな場合は1つだけ**

## 問題の要約

馬 i は機嫌 A_i と丁寧さ B_i（1 か 2）を持ちます。1頭ずつ水浴びし、馬の満足度は「自分の機嫌 × 直前の馬の丁寧さ」（最初の馬は機嫌のまま）です。1頭の値を変えるたびに、順番を自由に決めたときの、満足度の合計の最大を答えてください。

- N, Q ≤ 2×10^5

## 考え方

丁寧さ 2 の馬を「2の馬」、1 の馬を「1の馬」と呼びます。2の馬のすぐ後の馬は、機嫌が2倍になります。2の馬が c 頭いれば、2倍にできるのは c 頭までです。

一番よいのは、**機嫌の大きい方から c 頭**を2倍にすることです。合計は `ΣA + （大きい方から c 個の合計）`。

### できない場合

2倍にしたい馬の直前には、2の馬が必要です。2倍にしたい c 頭が、**ちょうど2の馬の全員**だと、「2の馬の直前は2の馬、その直前も2の馬、…」と、いつまでも続いてしまい、並べられません。1頭でも1の馬が入っていれば、うまく並べられます。

だめな場合は、1頭だけあきらめます。2の馬の中で一番小さいものをやめて、代わりに、1の馬の中で一番大きいものを2倍にします（1の馬がいなければ、やめるだけ）。

だから、答えは

```
ΣA + （大きい方から c 個の合計） − max(0, 2の馬の最小 − 1の馬の最大)
```

です（だめな場合は、2の馬の最小 ≥ 1の馬の最大 のときだけ。同じ値なら、損は 0）。

### データの持ち方

大きい方から c 個の合計は、値を場所にした **BIT** で求めます。最小と最大は、**優先度付きキュー**に入れておき、古いものは見つけたときに捨てます。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 2
5 1
4 2
2 1
1 3 2
3 2 1
```

出力
```text
15
15
```

1 回目の後は (3,2), (4,2), (2,1) で、合計 9 に 4 + 3 を足し、3 − 2 = 1 を引いて 15 です。

## コード

```python
import sys
from heapq import heapify, heappop, heappush


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = [0] + data[2:2 + 2 * N:2]
    B = [0] + data[3:3 + 2 * N:2]
    V = 1 << 20
    count = [0] * (V + 1)
    total = [0] * (V + 1)
    for a in A[1:]:
        count[a] += 1
        total[a] += a
    for i in range(1, V + 1):
        j = i + (i & -i)
        if j <= V:
            count[j] += count[i]
            total[j] += total[i]
    twos = [(A[i], i) for i in range(1, N + 1) if B[i] == 2]  # 小さい順
    ones = [(-A[i], i) for i in range(1, N + 1) if B[i] == 1]  # 大きい順
    heapify(twos)
    heapify(ones)
    c = len(twos)
    everything = sum(A)
    out = []
    for q in range(2 + 2 * N, 2 + 2 * N + 3 * Q, 3):
        w, x, y = data[q], data[q + 1], data[q + 2]
        a = A[w]
        everything += x - a
        i = a
        while i <= V:
            count[i] -= 1
            total[i] -= a
            i += i & -i
        i = x
        while i <= V:
            count[i] += 1
            total[i] += x
            i += i & -i
        c += y - B[w]
        A[w], B[w] = x, y
        if y == 2:
            heappush(twos, (x, w))
        else:
            heappush(ones, (-x, w))
        # 小さい方から N - c 個の合計を求める
        rest = N - c
        small = 0
        pos = 0
        step = V
        while step:
            j = pos + step
            if j <= V and count[j] <= rest:
                pos = j
                rest -= count[j]
                small += total[j]
            step >>= 1
        small += rest * (pos + 1)
        ans = 2 * everything - small
        if c > 0:
            while B[twos[0][1]] != 2 or A[twos[0][1]] != twos[0][0]:
                heappop(twos)
            loss = twos[0][0]
            if c < N:
                while B[ones[0][1]] != 1 or A[ones[0][1]] != -ones[0][0]:
                    heappop(ones)
                loss += ones[0][0]
            if loss > 0:
                ans -= loss
        out.append(ans)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log V)

## 間違えやすいところ

- 全員が2の馬のときは、最初の馬だけは2倍にできません。

## 覚えておきたいこと

並べ方の最適化は、**理想の形**を考えてから、できない場合だけを直す。
