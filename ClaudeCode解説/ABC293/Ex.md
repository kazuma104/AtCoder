# ABC293 Ex - Optimal Path Decomposition

[問題ページ](https://atcoder.jp/contests/abc293/tasks/abc293_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：答えを決めて、下から一番浅い塗り方を選ぶ**

## 問題の要約

木の頂点を色で塗ります。同じ色の頂点は、1本の道の形につながっていなければなりません。どの道にも K 種類以下の色しか出てこないように塗れる、最小の K を求めてください。

- N ≤ 2×10^5

## 考え方

木を何本かの道に分けると、どの頂点からも、通る道の本数を `log N` くらいにできることが知られています。だから、答えは**とても小さい**（30以下くらい）です。K を決めて「できるか」を調べ、二分探索します。

### K を決めたときの判定

葉から順に、頂点 v について、

```
f[v][c] = v と同じ色の子が c 個（0, 1, 2）のとき、
          「v から下へ行く道に出てくる色の数の最大」の最小値
```

を求めます。下の部分木の中では、どの道も K 色以下とします。

子 u を1つずつ合わせるとき、

- 違う色にする：u から下の色の数 + 1（u の c は何でもよい）
- 同じ色にする：u から下の色の数のまま（u の c は 1 以下。道がのびるから）

の2つがあります。今までの最大が x、新しい子の方が y のとき、x の方の子から v を通って y の方へ行く道の色の数は、v の色が重なるので `x + y − 1` です。これが **K 以下**のときだけ合わせられ、最大は `max(x, y)` になります。

最大は小さい方が後で得なので、最小値だけを覚えれば十分です。

## 小さい例で確認

入力
```text
6
3 4
3 6
6 2
2 1
5 6
```

出力
```text
2
```

4-3-6-2-1 を1色、5 を別の色で塗ります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        a, b = data[i], data[i + 1]
        graph[a].append(b)
        graph[b].append(a)
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    order.reverse()
    INF = 100

    def possible(K):
        f0 = [1] * (N + 1)
        f1 = [INF] * (N + 1)
        f2 = [INF] * (N + 1)
        for v in order:
            a, b, c = f0[v], f1[v], f2[v]
            same = a if a < b else b
            other = (same if same < c else c) + 1
            if other > INF:
                return False
            if v == 1:
                return True
            p = parent[v]
            x, y, z = f0[p], f1[p], f2[p]
            # 違う色にする
            limit = K + 1 - other
            nx = (x if x > other else other) if x <= limit else INF
            ny = (y if y > other else other) if y <= limit else INF
            nz = (z if z > other else other) if z <= limit else INF
            # 同じ色にする
            limit = K + 1 - same
            if x <= limit:
                t = x if x > same else same
                if t < ny:
                    ny = t
            if y <= limit:
                t = y if y > same else same
                if t < nz:
                    nz = t
            f0[p], f1[p], f2[p] = nx, ny, nz

    low, high = 0, 50
    while high - low > 1:
        K = (low + high) // 2
        if possible(K):
            high = K
        else:
            low = K
    print(high)


main()
```

計算量：O(N log(答えの上限))

## 間違えやすいところ

- 同じ色の子は2つまでです（道が枝分かれしてはいけない）。

## 覚えておきたいこと

木の最小の最大値は、**答えを決めて、下から「一番浅い」形を選ぶ**。
