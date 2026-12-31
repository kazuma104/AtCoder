# ABC447 G - Div. 1 & Div. 2

[問題ページ](https://atcoder.jp/contests/abc447/tasks/abc447_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：使う可能性のある候補だけを残す**

## 問題の要約

N 個の問題（番号 i、ジャンル K_i、面白さ A_i）から6つ選びます。番号順に i_1 < … < i_6 として、i_1〜i_4 のジャンルが全部違い、i_3〜i_6 のジャンルも全部違うとき、面白さの合計の最大を求めてください。

- N ≤ 10^5

## 考え方

前半 `(i_1, i_2, i_3)` と、後半 `(i_4, i_5, i_6)` に分けます。

### 前半の候補

i_3 を決めます。i_1, i_2 は、i_3 より前の、K_3 と違うジャンルから選びます。後半から見て使えないジャンルは K_4 の1つだけなので、ジャンルごとの最大のうち、**上位 3 つ**だけを考えれば十分です。その中の2つを選ぶ3通りを候補にします。後半も同じように、i_4 ごとに3通りです。

### 組み合わせの条件

前半の候補（ジャンル a, b, c。c が i_3）と、後半の候補（ジャンル x が i_4、y, z が i_5, i_6）が組めるのは、

- x が a, b, c のどれとも違う
- c が y, z のどちらとも違う

ときです。i_4 を左から順に動かし、それより前の i_3 の候補を、合計の大きい順のリストに入れておいて、**最初に組めるもの**を選びます。

### リストを短くする

候補 e が必要なのは、「e とは組めて、e より大きい候補の**どれとも組めない**」後半があり得るときだけです。そのような (x, y, z) があるかを、次のように探します。

- e より大きい候補で、まだ組めてしまうものを1つ見つける
- それと組めなくするには、「x をそのジャンル a, b, c のどれかにする」か、「y か z を c にする」しかない。全部試す

決められるのは x が1つ、y と z で2つだけなので、すぐに終わります。しかも、必要な候補は、いつも 35 個以下になることが知られています。リストが長くなったときだけ、まとめて整理します。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
7
1 5
2 3
3 4
4 1
1 6
2 2
2 9
```

出力
```text
28
```

i = 1, 2, 3, 4, 5, 7 を選び、 5 + 3 + 4 + 1 + 6 + 9 = 28 です。

## コード

```python
import sys
from bisect import insort


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    K, A = data[1::2], data[2::2]

    def add(top, k, a):  # ジャンルごとの最大の、上位 4 つを更新する
        for i in range(len(top)):
            if top[i][1] == k:
                if top[i][0] >= a:
                    return
                del top[i]
                break
        top.append((a, k))
        top.sort(reverse=True)
        del top[4:]

    def pairs(top, k):  # k 以外の上位 3 つから 2 つを選ぶ
        t = [x for x in top if x[1] != k][:3]
        for i in range(len(t)):
            for j in range(i):
                yield t[i][0] + t[j][0], t[i][1], t[j][1]

    def needed(kept, e, x, y, z):  # e と組めて、kept のどれとも組めない後半があるか
        for v, a, b, c in kept:
            if x == a or x == b or x == c or y == c or z == c:
                continue
            if x == 0:
                for g in (a, b, c):
                    if g != e[1] and g != e[2] and g != e[3] and needed(kept, e, g, y, z):
                        return True
            if c != e[3]:
                if y == 0:
                    return needed(kept, e, x, c, z)
                if z == 0:
                    return needed(kept, e, x, y, c)
            return False
        return True

    back = [None] * N
    top = []
    for i in range(N - 1, -1, -1):
        back[i] = list(pairs(top, K[i]))
        add(top, K[i], A[i])
    cands = []  # (-合計, i_1, i_2, i_3 のジャンル)
    top = []
    ans = -1
    for i in range(N):
        x = K[i]
        for v, y, z in back[i]:
            for w, a, b, c in cands:
                if x != a and x != b and x != c and y != c and z != c:
                    if v - w + A[i] > ans:
                        ans = v - w + A[i]
                    break
        for v, a, b in pairs(top, x):
            insort(cands, (-v - A[i], a, b, x))
        if len(cands) > 100:
            kept = []
            for e in cands:
                if needed(kept, e, 0, 0, 0):
                    kept.append(e)
            cands = kept
        add(top, x, A[i])
    print(ans)


main()
```

計算量：O(N × 小さい定数)

## 間違えやすいところ

- i_1, i_2 と i_5, i_6 は、同じジャンルでもかまいません。

## 覚えておきたいこと

「組めないもの」が少ない2つを合わせるときは、**大きい順に、どうしても必要な候補だけ**を残せば、数が一定以下になる。
