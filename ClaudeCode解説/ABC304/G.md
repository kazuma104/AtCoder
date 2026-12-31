# ABC304 G - Max of Medians

[問題ページ](https://atcoder.jp/contests/abc304/tasks/abc304_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上の桁から決めて、組を最大何個作れるか調べる**

## 問題の要約

2N 個の数を2つずつ組にして、それぞれの XOR を作ります。その N 個の数の中央値（大きい方から数えて、半分（切り上げ）番目）の最大値を求めてください。

- N ≤ 10^5、値は 2^30 未満

## 考え方

中央値を X 以上にできるのは、「XOR が X 以上になる組を `N − N÷2`（切り捨て）個以上作れる」ときです（残りは自由に組にする）。X は、上のビットから順に「1 にできるか」を試して決めます。

### 作れる組の最大の個数

X の一番上の 1 のビットを k とします。k より上のビットが同じ数を、1つの**グループ**にします。

- 違うグループの2つは、必ず XOR が X より大きい
- 同じグループでは、条件を満たすものと、そうでないものがある

一番大きいグループが全体の半分以下なら、全部を違うグループ同士で組にできます。半分より大きいなら、「そのグループの中で作れる組の最大」＋「ほかのグループの数の個数」（N まで）です。

### グループの中の最大

下の b ビットを除いた部分が p の数の集まりを、p と書きます。`f_b(p)` = 「p と、相手 `p XOR (X の上の部分)` の間で作れる組の最大」とします。下から上へ計算します。0 と 1 の子を考えると、

- X のそのビットが 1：0 の子は相手の 1 の子と、1 の子は相手の 0 の子としか組めないので、`f(0の子) + f(1の子)`
- X のそのビットが 0：0 の子と相手の 1 の子など、ビットが違えば自由に組める。最大の個数は、次の4つの最小値になる（**最小点被覆の定理**）

```
p の個数、相手の個数、
（両方の 0 の子の個数）+ f(1の子)、（両方の 1 の子の個数）+ f(0の子)
```

X の下の方が全部 0 のところでは、`f = min(p の個数, 相手の個数)` なので、そこから始められます。numpy で、段ごとにまとめて計算します。

## 小さい例で確認

入力
```text
4
4 0 0 11 2 7 9 5
```

出力
```text
14
```

(11, 5) と (9, 7) を組にすると、どちらも 14 です。4つのうち上から2番目が中央値です。

## コード

```python
import numpy as np

N = int(input())
A = np.sort(np.array(input().split(), dtype=np.int64))
need = N - N // 2
LOG = 30

# 段 b ごとに、下 b ビットを除いた値の種類、始まりの場所、個数を用意する
levels = []
for b in range(LOG + 1):
    values = A >> b
    start = np.flatnonzero(np.r_[True, values[1:] != values[:-1]])
    levels.append((values[start], start, np.diff(np.r_[start, 2 * N])))


def enough(X, low):  # X の下 low ビットは 0
    k = X.bit_length() - 1
    top, start, size = levels[k + 1]
    g = int(size.argmax())  # 一番大きいグループ
    big = int(size[g])
    rest = 2 * N - big
    if big <= N:
        return True
    left, right = int(start[g]), int(start[g]) + big
    f = None
    for b in range(low, k + 1):
        value, begin, count = levels[b]
        l, r = np.searchsorted(begin, (left, right))
        value, count, begin = value[l:r], count[l:r], begin[l:r]
        # 相手の番号を探す
        partner = value ^ (X >> b)
        index = np.minimum(np.searchsorted(value, partner), len(value) - 1)
        other = np.where(value[index] == partner, count[index], 0)
        if f is None:
            f = np.minimum(count, other)
        else:
            # 1 つ下の段の子から計算する
            first = np.searchsorted(child_begin, begin)
            if X >> (b - 1) & 1:
                f = np.add.reduceat(f, first)
            else:
                bit = child_value & 1
                both = child_count + child_other
                zeros = np.add.reduceat(np.where(bit == 0, child_count, 0), first)
                f0 = np.add.reduceat(np.where(bit == 0, f, 0), first)
                f1 = np.add.reduceat(np.where(bit == 1, f, 0), first)
                # 相手の 0 の子の個数
                zeros_other = np.where(value[index] == partner, zeros[index], 0)
                case0 = zeros + zeros_other + f1
                case1 = count + other - zeros - zeros_other + f0
                f = np.minimum(np.minimum(count, other), np.minimum(case0, case1))
        child_value, child_begin, child_count, child_other = value, begin, count, other
    inside = int(f.sum()) // 2  # p と相手の両方から数えている
    return min(N, inside + rest) >= need


ans = 0
for k in range(LOG - 1, -1, -1):
    if enough(ans | 1 << k, k):
        ans |= 1 << k
print(ans)
```

計算量：O(N log² A)

## 間違えやすいところ

- 数の列は 2N 個、XOR の列は N 個です。

## 覚えておきたいこと

XOR の組の問題は、**上のビットから木（トライ木）のように分けて**考える。二部グラフの最大の組の数は、最小点被覆の個数と同じ。
