# ABC302 Ex - Ball Collector

[問題ページ](https://atcoder.jp/contests/abc302/tasks/abc302_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：もどせる UnionFind を木の上で使う**

## 問題の要約

木の頂点ごとに、数 A_i と B_i のボールがあります。頂点 1 から v まで行く間に、通った頂点（両端も含む）でどちらか1個ずつ取ります。取った数の種類の最大値を、v = 2〜N について求めてください。

- N ≤ 2×10^5

## 考え方

### グラフに直す

数を頂点とし、木の頂点 i を「A_i と B_i を結ぶ辺」と考えます。ボールを1つ選ぶことは、辺ごとに片方の端を選ぶことです。

つながったかたまりで、数（頂点）が x 個、辺が y 本なら、選べる種類は最大で `min(x, y)` 個です（辺が `x − 1` 本の木なら x − 1 個、輪が1つでもあれば全部）。

### 道に沿って辺を足す

木を深さ優先で進み、頂点に入るときに辺を足し、もどるときに**足す前の状態にもどします**。

UnionFind は、「小さい方を大きい方につなぐ」だけにして、道を短くする工夫（経路圧縮）をしなければ、最後につないだものを簡単に取り消せます。1回が O(log N) です。

かたまりごとに、頂点の数と、「もう輪があるか」を持ちます。辺を足して答えが1増えるのは、

- 違うかたまりをつなぐとき：両方に輪がある場合以外
- 同じかたまりの中のとき：まだ輪がない場合

です。

## 小さい例で確認

入力
```text
4
1 2
2 3
3 4
1 2
1 2
2 3
2 4
```

出力
```text
2 3 3
```

1 → 2 → 4 では、数 1, 2, 3 が輪を作り、3種類です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = [0] + data[1:2 * N + 1:2]
    B = [0] + data[2:2 * N + 1:2]
    graph = [[] for _ in range(N + 1)]
    for i in range(2 * N + 1, 4 * N - 1, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    parent = list(range(N + 1))
    size = [1] * (N + 1)
    ring = [0] * (N + 1)  # かたまりに輪があるか
    ans = [0] * (N + 1)
    history = [None] * (N + 1)
    above = [0] * (N + 1)
    now = 0
    stack = [1]
    while stack:
        v = stack.pop()
        if v > 0:  # 頂点に入る
            a, b = A[v], B[v]
            while parent[a] != a:
                a = parent[a]
            while parent[b] != b:
                b = parent[b]
            if size[a] < size[b]:
                a, b = b, a
            history[v] = (a, b, ring[a], now)
            if a == b:
                if not ring[a]:
                    ring[a] = 1
                    now += 1
            else:
                if not (ring[a] and ring[b]):
                    now += 1
                parent[b] = a
                size[a] += size[b]
                ring[a] |= ring[b]
            ans[v] = now
            stack.append(-v)
            for u in graph[v]:
                if u != above[v]:
                    above[u] = v
                    stack.append(u)
        else:  # 頂点から出る（足す前にもどす）
            a, b, r, now = history[-v]
            ring[a] = r
            if a != b:
                parent[b] = b
                size[a] -= size[b]
    print(*ans[2:])


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 経路圧縮をすると、もどすのが難しくなります。

## 覚えておきたいこと

「2つから1つ選ぶ」は、**グラフの辺**と考える。木の道に沿って状態を変えるなら、**もどせる UnionFind**。
