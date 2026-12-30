# ABC437 G - Colorful Christmas Tree

[問題ページ](https://atcoder.jp/contests/abc437/tasks/abc437_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：頂点ごとの順番だけを決めれば、全体の順番ができる**

## 問題の要約

木の頂点は赤・緑・青のどれかの色です。「両はしの色が違う辺を1本取り、両はしの色を 赤→緑→青→赤 と1つ進める」ことをくり返して、全部の辺を取れるか判定し、できるなら取る順番を1つ求めてください（N² の合計は 2000² 以下）。

## 考え方

### 頂点ごとの順番

頂点 v の色は、v につながる辺を取るたびに1つ進みます。だから、辺 (u, v) を取れるかどうかは、「u にとって何番目に取る辺か」「v にとって何番目か」だけで（しかも 3 で割った余りだけで）決まります。

しかも、木では、頂点ごとに好きな順番を決めても、全体で矛盾（輪になる前後関係）は起きません。木には輪がないからです。

だから、**頂点ごとに、辺に 0, 1, 2, … の順番を付ける**問題になります。

### 葉から調べる

`can[v]` = 「親への辺を、v にとって（3 で割った余りが）t 番目に取る」ことができる t の集合、とします。

子 u の `can[u]` が決まっているとき、辺 (v, u) を v にとって t 番目に取れるのは、色が違うような u 側の番号が can[u] にあるときです。

- can[u] に 2 つ以上あれば、t は何でもよい
- 1 つだけなら、t のうち 1 つだけが**だめ**
- 空なら、全体が不可能

v の辺の順番のうち、余りが t のものは n_t 個です。子は「だめな余り」を多くても1つ持つので、うまく割り当てられる条件は、

```
（余り t がだめな子の数） ≤ （余りが t でない順番の数）   （t = 0, 1, 2）
```

だけです（ホールの定理）。割り当てを作るときは、1人ずつ、この条件が壊れないように選べばよいです。

### 順番を作る

根から順に割り当てを決め、頂点ごとに「前の辺 → 次の辺」の関係を作り、**トポロジカルソート**で全体の順番にします。

## 小さい例で確認

入力
```text
2
3
RGB
1 2
2 3
2
RR
1 2
```

出力
```text
Yes
2 1
No
```

どちらの辺からでも試せます。辺 1（R と G）を先に取ると G と B になり、辺 2 は B と B で取れないので、辺 2 から取ります。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    p = 1
    out = []

    def fits(slots, bad):  # 余りごとの順番の数と、だめな子の数から、割り当てられるか
        total = slots[0] + slots[1] + slots[2]
        return all(slots[t] >= 0 and bad[t] <= total - slots[t] for t in range(3))

    for _ in range(int(data[0])):
        N = int(data[p])
        color = ["RGB".index(c) for c in data[p + 1]]
        graph = [[] for _ in range(N)]
        for i in range(1, N):
            u, v = int(data[p + 2 * i]) - 1, int(data[p + 2 * i + 1]) - 1
            graph[u].append((v, i))
            graph[v].append((u, i))
        p += 2 * N
        parent = [-1] * N
        order = [0]
        for v in order:
            for u, i in graph[v]:
                if u != parent[v]:
                    parent[u] = v
                    order.append(u)
        can = [[] for _ in range(N)]
        ok = True
        for v in reversed(order):
            d = len(graph[v])
            slots = [(d + 2 - t) // 3 for t in range(3)]
            bad = [0, 0, 0]
            for u, i in graph[v]:
                if u != parent[v]:
                    if not can[u]:
                        ok = False
                    elif len(can[u]) == 1:
                        # color[u] + s と color[v] + t が同じになる t がだめ
                        bad[(color[u] + can[u][0] - color[v]) % 3] += 1
            if v == 0:
                if not fits(slots, bad):
                    ok = False
            else:
                for t in range(3):
                    slots[t] -= 1
                    if fits(slots, bad):
                        can[v].append(t)
                    slots[t] += 1
            if not ok:
                break
        if not ok:
            out.append("No")
            continue
        after = [[] for _ in range(N)]  # 辺 -> すぐ後に取る辺
        before = [0] * N  # 辺の前に取らなければならない辺の数
        fixed = [-1] * N  # 親への辺の、順番の余り
        for v in order:
            d = len(graph[v])
            slots = [(d + 2 - t) // 3 for t in range(3)]
            unused = [t for t in range(3)]  # 余り t の、次に使う順番
            line = [0] * d
            children = []
            bad = [0, 0, 0]
            for u, i in graph[v]:
                if u == parent[v]:
                    t = fixed[v]
                    line[t] = i
                    unused[t] += 3
                    slots[t] -= 1
                else:
                    f = -1
                    if len(can[u]) == 1:
                        f = (color[u] + can[u][0] - color[v]) % 3
                        bad[f] += 1
                    children.append((u, i, f))
            for u, i, f in children:
                if f >= 0:
                    bad[f] -= 1
                for t in range(3):
                    if t != f:
                        slots[t] -= 1
                        if fits(slots, bad):
                            break
                        slots[t] += 1
                line[unused[t]] = i
                unused[t] += 3
                for s in can[u]:
                    if (color[u] + s - color[v] - t) % 3 != 0:
                        fixed[u] = s
                        break
            for a, b in zip(line, line[1:]):
                after[a].append(b)
                before[b] += 1
        queue = [i for i in range(1, N) if before[i] == 0]
        for a in queue:
            for b in after[a]:
                before[b] -= 1
                if before[b] == 0:
                    queue.append(b)
        out.append("Yes")
        out.append(" ".join(map(str, queue)))
    print("\n".join(out))


main()
```

計算量：O(N)

## 間違えやすいところ

- 色は、辺を取った後に進みます。最初に取る辺は「0 番目」と数えます。

## 覚えておきたいこと

木の辺に順番を付ける問題は、**頂点ごとの順番を自由に決めてよい**（矛盾しない）。後は木 DP。
