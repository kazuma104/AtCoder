# ABC359 G - Sum of Tree Distance

[問題ページ](https://atcoder.jp/contests/abc359/tasks/abc359_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辺ごとに、両側の同じ色の個数を掛ける**

## 問題の要約

木の頂点に色 A_i がついています。同じ色の頂点の組の、距離の合計を求めてください。

- N ≤ 2×10^5

## 考え方

### 辺ごとに数える

辺が使われる回数は、色 c ごとに、「辺の下側の c の個数 × 上側の c の個数」です。色 c が全部で `T_c` 個、頂点 v の部分木に `k` 個あれば、v とその親の間の辺は `k × (T_c − k)` 回使われます。

だから、頂点 v ごとに、`F(v) = Σ_c k_c × (T_c − k_c)` が分かればよいです。

### 小さい方を大きい方に混ぜる

部分木の「色 → 個数」の辞書を、子から順に親へ混ぜていきます。このとき、**小さい辞書を大きい辞書に混ぜる**と、1つの要素が動く回数は log N 回以下になります（動くたびに、入っている辞書が2倍以上になるため）。

F の値も辞書といっしょに持ち、個数が変わった色の分だけ直します。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4
3 4
4 2
1 2
2 1 1 2
```

出力
```text
4
```

頂点 1 と 4 の距離が 2、頂点 2 と 3 の距離も 2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    A = [0] + data[2 * N - 1:]
    T = [0] * (N + 1)
    for a in A[1:]:
        T[a] += 1
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    count = [{A[v]: 1} for v in range(N + 1)]
    F = [T[A[v]] - 1 for v in range(N + 1)]
    ans = 0
    for v in reversed(order):  # 子から順に
        ans += F[v]
        p = parent[v]
        if p == 0:
            break
        big, small, f = count[p], count[v], F[p]
        if len(big) < len(small):
            big, small, f = small, big, F[v]
        for c, k in small.items():
            old = big.get(c, 0)
            t = T[c]
            f += (old + k) * (t - old - k) - old * (t - old)
            big[c] = old + k
        count[p] = big
        F[p] = f
        count[v] = None
    print(ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- いつも子を親に混ぜると、まっすぐな木で O(N²) になります。大きい方に混ぜます。

## 覚えておきたいこと

部分木の辞書は、**小さい方を大きい方に混ぜる**（マージテク）。
