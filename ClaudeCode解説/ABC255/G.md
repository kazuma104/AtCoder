# ABC255 G - Constrained Nim

[問題ページ](https://atcoder.jp/contests/abc255/tasks/abc255_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：特別な山だけグランディ数を調べる**

## 問題の要約

N 個の石の山で、交互に1つの山から1個以上取ります。ただし「ちょうど X 個の山から Y 個取る」ことができない禁じ手が M 種類あります。どちらが勝ちますか。

- N, M ≤ 2×10^5、数 ≤ 10^18

## 考え方

### グランディ数

山ごとの**グランディ数**（1回で行ける山のグランディ数に出てこない、最小の 0 以上の整数）を求め、全部の XOR が 0 でなければ先手の勝ちです。

### 普通の山

禁じ手がない山 x からは、0〜x−1 個の全部に行けます。x より小さい山のグランディ数は 0, 1, …, m が全部出てくるので、x のグランディ数は**今までの最大 + 1** です。

### 禁じ手がある山

禁じ手で行けない山のグランディ数を調べます。ある値 v について、「v を持つ小さい山の個数」と「v を持つ、行けない山の個数」が同じなら、v には行けません。そのような v の最小がグランディ数です。なければ、今までの最大 + 1 です。

小さい値になったときは、「最大」が増えないので、それより後の山のグランディ数が1つずつずれます。このような山（ずれた山）は M 個以下なので、並べて持っておき、二分探索でずれの数を求めます。

## 小さい例で確認

入力
```text
2 1
2 3
2 2
```

出力
```text
Takahashi
```

2個の山から2個取れないので、2個の山は 1 だけに行けて、グランディ数は 0 です。

## コード

```python
import sys
from bisect import bisect_right
from collections import defaultdict


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A = data[2:2 + N]
    ban = defaultdict(list)
    for i in range(2 + N, 2 + N + 2 * M, 2):
        ban[data[i]].append(data[i] - data[i + 1])  # 行けない山の大きさ

    shifted = []  # 最大が増えなかった山（小さい順）
    special = {}  # その山のグランディ数
    many = {}  # 2 つ以上の山にある値の個数

    def grundy(x):
        if x in special:
            return special[x]
        return x - bisect_right(shifted, x)

    for x in sorted(ban):
        blocked = {}
        for y in ban[x]:
            g = grundy(y)
            blocked[g] = blocked.get(g, 0) + 1
        best = -1
        for g, c in blocked.items():
            if c == many.get(g, 1) and (best < 0 or g < best):
                best = g
        if best >= 0:
            special[x] = best
            shifted.append(x)
            many[best] = many.get(best, 1) + 1

    total = 0
    for a in A:
        total ^= grundy(a)
    print("Takahashi" if total else "Aoki")


main()
```

計算量：O((N + M) log M)

## 間違えやすいところ

- 同じグランディ数の山がほかにもあれば、1つが禁じ手でも、その値には行けます。

## 覚えておきたいこと

大きな数のゲームでも、**特別な場所だけ**グランディ数を計算し、ほかは規則で求める。
