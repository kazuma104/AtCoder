# ABC346 G - Alone

[問題ページ](https://atcoder.jp/contests/abc346/tasks/abc346_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「1度だけ」の範囲は長方形になる**

## 問題の要約

数列 A の連続する区間 (L, R) のうち、「1度だけ現れる数」が1つでもあるものは何個ありますか。

- N ≤ 2×10^5

## 考え方

### 長方形にする

要素 A_i が、区間 [L, R] の中で1度だけ現れるのは、

- L は、「前に同じ数が出てきた場所」より後ろで、i 以下
- R は、i 以上で、「次に同じ数が出てくる場所」より前

のときです。L と R を平面の座標と見ると、これは**長方形**です。

答えは、N 個の長方形の、どれかに含まれる点の個数（重なりは1回だけ数える）です。

### 長方形の重なりの面積

L を 1 から順に動かしながら、R の軸の上で「今、何個の長方形に覆われているか」を**セグメント木**で管理します。

- 長方形が始まる：R の範囲に +1
- 長方形が終わる：R の範囲に −1
- 覆われている R の個数を、答えに足す

それぞれの区間に、`cover`（その区間全体を覆う長方形の数）と、`length`（覆われている個数）を持たせます。cover が 1 以上なら length は区間の長さ、0 なら、左右の length の合計です。足した範囲と同じ範囲を後で引くので、cover を下に渡す必要はありません。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5
1 2 2 1 2
```

出力
```text
12
```

15 個の区間のうち、(2,3) と、1 と 2 がどちらも2度以上の (1,4), (1,5) だけがだめです。

## コード

```python
import sys


def main():
    N = int(sys.stdin.readline())
    A = list(map(int, sys.stdin.readline().split()))
    size = 1
    while size < N:
        size *= 2
    cover = [0] * (2 * size)
    length = [0] * (2 * size)
    full = [1] * (2 * size)
    for i in range(size - 1, 0, -1):
        full[i] = 2 * full[2 * i]

    def add(l, r, x):  # R の範囲 [l, r)
        l += size
        r += size
        a, b = l, r - 1
        while l < r:
            if l & 1:
                cover[l] += x
                fix(l)
                l += 1
            if r & 1:
                r -= 1
                cover[r] += x
                fix(r)
            l >>= 1
            r >>= 1
        a >>= 1
        b >>= 1
        while a:
            fix(a)
            if a != b:
                fix(b)
            a >>= 1
            b >>= 1

    def fix(v):
        if cover[v]:
            length[v] = full[v]
        elif v < size:
            length[v] = length[2 * v] + length[2 * v + 1]
        else:
            length[v] = 0

    before = [-1] * N  # 前に同じ数が出てきた場所
    after = [N] * N  # 次に同じ数が出てくる場所
    last = {}
    for i, a in enumerate(A):
        if a in last:
            before[i] = last[a]
            after[last[a]] = i
        last[a] = i
    start = [[] for _ in range(N + 1)]
    for i in range(N):
        start[before[i] + 1].append(i)
    ans = 0
    for L in range(N):
        for i in start[L]:
            add(i, after[i], 1)
        ans += length[1]
        add(L, after[L], -1)  # 要素 L の長方形は L = L まで
    print(ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- それぞれの要素の個数を足すと、1度だけの数が2つ以上ある区間を、何度も数えてしまいます。

## 覚えておきたいこと

区間 (L, R) の条件が、「L も R も範囲」なら、**長方形の重なりの面積**になる。
