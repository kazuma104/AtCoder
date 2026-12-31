# ABC448 G - Conquest

[問題ページ](https://atcoder.jp/contests/abc448/tasks/abc448_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：BAN しても変わらない相手をまとめ、小さいゲームにする**

## 問題の要約

高橋くんは N 個、青木くんは 3 個のデッキを見せます。2人は同時に相手のデッキを1つ BAN し、その後、同時に自分のデッキを1つ選んで戦います。デッキ i と j の高橋くんの勝率は分かっています。2人が最善のとき、高橋くんの勝率を求めてください（N の合計は 5×10^4 以下）。

## 考え方

同時に選ぶゲームなので、2人とも、選び方を**確率で混ぜる**のが最善です。

### BAN の後の戦い

高橋くんが青木くんの1つを BAN すると、青木くんのデッキは2つです。青木くんが、1つ目を確率 q で選ぶとすると、高橋くんがデッキ i を選んだときの勝率は、q の**1次式（直線）**です。高橋くんは一番高い直線を選ぶので、青木くんは「全部の直線の上側」が一番低くなる q を選びます。

一番低い所を決めているのは、2本以下の直線です。右下がりの直線と右上がりの直線の交点を求め、そこでもっと高い直線があれば取りかえる、とくり返すと、すぐに見つかります。

### 青木くんの BAN

青木くんがデッキ i を BAN しても、上の **2本以下の直線**に入っていなければ、勝率は変わりません。だから、意味がある i は、（高橋くんの BAN 3 通り）×（2本）= 6 個以下です。それ以外は「何も変わらない」という1つの選び方にまとめます。

### BAN のゲーム

「青木くん 7 通り以下 × 高橋くん 3 通り」の、小さいゲームになります。高橋くんの確率を (a, b, 1 − a − b) とすると、最善の点は、次の直線のうち2本の交点のどれかです。

- 青木くんの2つの選び方で、勝率が同じになる直線
- 確率のどれかが 0 の直線

全部の交点を計算し、（青木くんの選び方の中での最小）が最大になるものを選びます。

## 小さい例で確認

入力
```text
1
3
500000 500000 500000
0 1000000 500000
1000000 0 500000
```

出力
```text
0.5
```

どのデッキも、対等になるように混ぜられます。

## コード

```python
import sys
import numpy as np


def battle(a, b):  # 直線 b + q (a - b) の上側の、一番低い値と、それを決める直線
    slope = a - b
    l = int(np.argmax(b * 2000000 + a))  # q = 0 で一番高い
    if slope[l] >= 0:
        return float(b[l]), (l,)
    r = int(np.argmax(a * 2000000 + b))  # q = 1 で一番高い
    if slope[r] <= 0:
        return float(a[r]), (r,)
    while True:
        q = (b[l] - b[r]) / (slope[r] - slope[l])
        value = b[l] + q * slope[l]
        line = b + q * slope
        m = int(np.argmax(line))
        if line[m] <= value + 1e-6:
            return float(value), (l, r)
        if slope[m] < 0:
            l = m
        elif slope[m] > 0:
            r = m
        else:
            return float(b[m]), (m,)


def game(V):  # V[i][j] = 青木くんが i、高橋くんが j を選んだときの値
    n = len(V)
    # 直線 x a + y b + z = 0
    lines = [V[i] - V[k] for i in range(n) for k in range(i)]
    lines = [(x - z, y - z, z) for x, y, z in lines]
    lines += [(1, 0, 0), (0, 1, 0), (1, 1, -1)]
    L = np.array(lines, dtype=float)
    x, y, z = L[:, 0], L[:, 1], L[:, 2]
    det = np.subtract.outer(np.zeros(len(L)), np.zeros(len(L))) + np.outer(x, y) - np.outer(y, x)
    ok = np.abs(det) > 1e-9
    a = (np.outer(y, z) - np.outer(z, y))[ok] / det[ok]
    b = (np.outer(z, x) - np.outer(x, z))[ok] / det[ok]
    ok = (a > -1e-9) & (b > -1e-9) & (a + b < 1 + 1e-9)
    P = np.array([a[ok], b[ok], 1 - a[ok] - b[ok]])
    return (V @ P).min(axis=0).max()


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    p = 1
    for _ in range(int(data[0])):
        N = int(data[p])
        X = data[p + 1:p + 1 + 3 * N].reshape(N, 3).T
        p += 1 + 3 * N
        columns = [(X[1], X[2]), (X[0], X[2]), (X[0], X[1])]
        base = []
        special = {}  # 意味のある BAN -> 3 通りの値
        for j in range(3):
            a, b = columns[j]
            value, support = battle(a, b)
            base.append(value)
            for i in support:
                special.setdefault(i, {})[j] = battle(np.delete(a, i), np.delete(b, i))[0]
        rows = [[s.get(j, base[j]) for j in range(3)] for s in special.values()]
        if len(special) < N:
            rows.append(base)
        print(game(np.array(rows)) / 10**6)


main()
```

計算量：O(N × くり返しの回数)

## 間違えやすいところ

- 1つの手だけを決めると、相手に読まれて損をします。確率で混ぜます。

## 覚えておきたいこと

同時に選ぶゲームは、**確率を混ぜた1次式の最小・最大**。影響のない選び方をまとめて、小さいゲームにする。
