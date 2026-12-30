# ABC227 H - Eat Them All

[問題ページ](https://atcoder.jp/contests/abc227/tasks/abc227_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一筆書きを作る**

## 問題の要約

3×3 のマスに猫缶が置かれています。(1,1) から始めて、「今のマスの猫缶を1つ食べて隣へ移動」を繰り返します。全部食べて (1,1) で終われるなら、その動きを1つ答えてください。

- 1 ≤ A ≤ 100

## 考え方

### 辺を通る回数で考える

マス v には A_v 回来て、A_v 回出ます。だから、「それぞれの辺を通る回数」を決めて、**マス v の辺の回数の合計が 2×A_v** になり、全体がつながっていれば、**一筆書き**（オイラー閉路）で動けます。

### 回数を決める

角のマス4つは、隣が辺の中央のマス2つだけです。時計回りに番号を付け、角 i から次の中央マスへの回数を `x_i`、前の中央マスへの回数を `2×角_i − x_i` とします。

中央マス j から真ん中へは、残りの

```
2×中央_j − x_j − (2×角_{j+1} − x_{j+1})
```

回です。これらが全部 0 以上で、市松模様の黒（角と真ん中）と白（中央）の合計が同じなら、真ん中の回数も自動的に合います。

### つながっていること

回数が 0 の辺があると、ばらばらになるかもしれません。そこで、「必ず1回以上通る辺」として、9マスをつなぐ**木**（8本の辺）を選びます。木の選び方は192通りしかないので、全部試します。

条件は全部「x_a − x_b ≤ 数」の形なので、最短距離（ベルマンフォード法）で解けます。

最後に、一筆書きの道を作ります（行き止まりまで進み、戻りながら記録する）。

## 小さい例で確認

入力
```text
1 1 1
1 1 1
1 1 1
```

出力
```text
NO
```

黒が5個、白が4個で合わないので、できません。

## コード

```python
from itertools import combinations

A = []
for _ in range(3):
    A += list(map(int, input().split()))
corner = [0, 2, 8, 6]  # 角のマス（時計回り）
side = [1, 5, 7, 3]  # 辺の中央のマス（時計回り）

# 辺の一覧：角→次の中央、角→前の中央、中央→真ん中
edges = [(corner[i], side[i]) for i in range(4)]
edges += [(corner[i], side[i - 1]) for i in range(4)]
edges += [(side[i], 4) for i in range(4)]


def is_tree(chosen):
    group = list(range(9))
    for e in chosen:
        a, b = edges[e]
        a, b = group[a], group[b]
        if a == b:
            return False
        group = [b if g == a else g for g in group]
    return True


def solve(low):
    # 辺 e を low[e] 回以上通る方法を探す。条件は x[a] <= x[b] + c（x[4] = 0）
    rules = []
    for i in range(4):
        full = 2 * A[corner[i]]
        rules.append((i, 4, full - low[4 + i]))
        rules.append((4, i, -low[i]))
        j = (i + 1) % 4
        rules.append((i, j, 2 * A[side[i]] - 2 * A[corner[j]] - low[8 + i]))
    x = [0] * 5
    for _ in range(6):
        changed = False
        for a, b, c in rules:
            if x[a] > x[b] + c:
                x[a] = x[b] + c
                changed = True
        if not changed:
            break
    else:
        return None
    x = [v - x[4] for v in x]
    times = x[:4] + [2 * A[corner[i]] - x[i] for i in range(4)]
    for i in range(4):
        times.append(2 * A[side[i]] - times[i] - times[4 + (i + 1) % 4])
    return times


answer = None
if sum(A[v] for v in side) == A[4] + sum(A[v] for v in corner):
    for chosen in combinations(range(12), 8):
        if is_tree(chosen):
            answer = solve([1 if e in chosen else 0 for e in range(12)])
            if answer:
                break
if not answer:
    print("NO")
else:
    count = {}
    for (a, b), t in zip(edges, answer):
        count[a, b] = count[b, a] = t
    # 一筆書き
    stack = [0]
    path = []
    while stack:
        v = stack[-1]
        for to in range(9):
            if count.get((v, to), 0) > 0:
                count[v, to] -= 1
                count[to, v] -= 1
                stack.append(to)
                break
        else:
            path.append(stack.pop())
    name = {1: "R", -1: "L", 3: "D", -3: "U"}
    print("".join(name[b - a] for a, b in zip(path, path[1:])))
```

計算量：O(木の選び方 × 小さい定数 + 猫缶の数)

## 間違えやすいところ

- 回数の条件が合っていても、全体がつながっていなければ一筆書きはできません。

## 覚えておきたいこと

「全部のマスを決まった回数通る」は、**辺の回数を決めてオイラー閉路**を作る。
