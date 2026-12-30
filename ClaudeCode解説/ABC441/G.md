# ABC441 G - Takoyaki and Flip

[問題ページ](https://atcoder.jp/contests/abc441/tasks/abc441_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：裏返すと 0 になることを、伝える情報に入れる**

## 問題の要約

N 枚の皿があり、最初は全部表で空です。「L〜R の表の皿に、たこ焼きを X 個ずつ置く」「L〜R のたこ焼きを全部食べて、皿をひっくり返す」「L〜R のたこ焼きの個数の最大を答える」を Q 回行ってください。

- N, Q ≤ 2×10^5

## 考え方

**遅延セグメント木**を使います。裏の皿は、いつも 0 個です。区間ごとに、

- `front` = 表の皿の個数の最大（表の皿がなければ、とても小さい数 NONE）
- `back` = 裏の皿があれば 0、なければ NONE

を持ちます。

### 操作

- X 個置く：front に X を足す（NONE はとても小さいので、足しても負のまま）
- ひっくり返す：全部 0 個になり、front と back が入れかわる

### 下に伝える情報

「ひっくり返した後に X 個置く」のように、操作が重なります。区間全体への操作は、いつも次の形にまとめられます。

- `turn` = 0: 一度もひっくり返していない、1: 食べて、向きは変わらない（偶数回）、2: 食べて、向きが変わる（奇数回）
- `plus` = その後に足す個数

後からひっくり返しが来たら、`plus` は 0 にもどり、turn が 1 ⇔ 2 と変わります（0 なら 2 になる）。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 5
1 1 4 3
2 2 3
1 1 5 2
3 2 3
3 1 5
```

出力
```text
0
5
```

2, 3 枚目は裏になって 0 個、1, 4 枚目は 5 個です。

## コード

```python
import sys


def main():
    NONE = -(10**17)  # 皿がないしるし
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    height = N.bit_length()
    size = 1 << height
    front = [0] * (2 * size)
    back = [NONE] * (2 * size)
    turn = [0] * (2 * size)
    plus = [0] * (2 * size)

    def apply(v, t, x):  # 区間 v 全体に、「t のひっくり返し、その後 x 個置く」
        if t == 0:
            front[v] += x
            plus[v] += x
            return
        f, b = front[v], back[v]
        f = f if f < 0 else 0  # 食べる
        if t == 1:
            front[v] = f + x
            turn[v] = turn[v] or 1
        else:
            front[v] = b + x
            back[v] = f
            turn[v] = 1 if turn[v] == 2 else 2
        plus[v] = x

    out = []
    p = 2
    for _ in range(Q):
        kind, l, r = data[p], data[p + 1] - 1 + size, data[p + 2] + size
        p += 3
        # 両はしの上にある区間の情報を、上から順に、下へ伝える
        for i in range(height, 0, -1):
            for v in (l >> i, (r - 1) >> i):
                if turn[v] or plus[v]:
                    t, x = turn[v], plus[v]
                    apply(2 * v, t, x)
                    apply(2 * v + 1, t, x)
                    turn[v] = plus[v] = 0
        a, b = l, r
        if kind == 3:
            best = 0
            while a < b:
                if a & 1:
                    if front[a] > best:
                        best = front[a]
                    a += 1
                if b & 1:
                    b -= 1
                    if front[b] > best:
                        best = front[b]
                a >>= 1
                b >>= 1
            out.append(best)
            continue
        if kind == 1:
            t, x = 0, data[p]
            p += 1
        else:
            t, x = 2, 0
        while a < b:
            if a & 1:
                apply(a, t, x)
                a += 1
            if b & 1:
                b -= 1
                apply(b, t, x)
            a >>= 1
            b >>= 1
        # 上の区間を計算し直す
        for i in range(1, height + 1):
            for v in (l >> i, (r - 1) >> i):
                if turn[v] == 0 and plus[v] == 0:
                    y, z = front[2 * v], front[2 * v + 1]
                    front[v] = y if y > z else z
                    y, z = back[2 * v], back[2 * v + 1]
                    back[v] = y if y > z else z
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- 裏の皿の 0 個も、最大の候補です（全部裏なら答えは 0）。

## 覚えておきたいこと

遅延セグメント木は、**重なった操作を1つの形にまとめられるか**を先に考える。
