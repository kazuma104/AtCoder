# ABC478 E - lt and le

[問題ページ](https://atcoder.jp/contests/abc478/tasks/abc478_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：強連結成分にまとめ、一番長い道の長さを値にする**

## 問題の要約

1〜N の整数の列 A で、Q 個の条件「`A_u ≤ A_v`」か「`A_u < A_v`」を全部満たすものがあるかを判定し、あれば1つ答えてください。

- N, Q ≤ 2×10^5

## 考え方

条件を、u から v への矢印と考えます。

### 輪の中は全部同じ

矢印をたどって輪になる頂点（**強連結成分**）は、`A_u ≤ … ≤ A_u` なので、全部同じ値でなければなりません。その中に `<` の矢印が1本でもあれば、No です。

### 値の決め方

成分をまとめると、輪のないグラフになります。矢印の順に、

```
値 = max（ 前の成分の値 + （< なら 1、≤ なら 0） ）
```

とします（最初は 1）。1 つの道で増える回数は、成分の個数より少ないので、値は N 以下になります。

### 強連結成分の求め方

1. 矢印の向きに深さ優先探索をし、終わった順に頂点を並べる
2. 終わったのが遅い頂点から、**逆向き**の矢印でたどれる頂点を、1つの成分にする

2 で見つかる成分の順は、矢印の順（前から後ろ）になっているので、そのまま値を計算できます。

## 小さい例で確認

入力
```text
3 3
0 1 2
1 2 3
0 1 3
```

出力
```text
Yes
1 1 2
```

1 ≤ 2 < 3 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    back = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 3 * Q, 3):
        t, u, v = data[i], data[i + 1], data[i + 2]
        graph[u].append(v)
        back[v].append((u, t))
    # 1. 終わった順に並べる
    order = []
    seen = [False] * (N + 1)
    for s in range(1, N + 1):
        if seen[s]:
            continue
        seen[s] = True
        stack = [s]
        while stack:
            v = stack[-1]
            if graph[v]:
                u = graph[v].pop()
                if not seen[u]:
                    seen[u] = True
                    stack.append(u)
            else:
                order.append(stack.pop())
    # 2. 逆向きにたどる
    A = [0] * (N + 1)
    group = [0] * (N + 1)
    for s in reversed(order):
        if group[s]:
            continue
        group[s] = s
        members = [s]
        value = 1
        for v in members:
            for u, t in back[v]:
                if group[u] == 0:
                    group[u] = s
                    members.append(u)
                elif group[u] != s:
                    value = max(value, A[u] + t)
        for v in members:
            A[v] = value
    for i in range(2, 2 + 3 * Q, 3):
        if data[i] == 1 and group[data[i + 1]] == group[data[i + 2]]:
            print("No")
            return
    print("Yes")
    print(*A[1:])


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- `u < u` のような、自分への矢印もあるかもしれません。これも No です。

## 覚えておきたいこと

大小の条件は**矢印のグラフ**。輪は同じ値、残りは一番長い道で値を決める。
