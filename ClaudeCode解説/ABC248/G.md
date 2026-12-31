# ABC248 G - GCD cost on the tree

[問題ページ](https://atcoder.jp/contests/abc248/tasks/abc248_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：約数ごとに木を分ける**

## 問題の要約

木の頂点に数 A_i があります。2頂点の道について、「頂点の数 × 道の上の A の最大公約数」を、全部の2頂点で合計してください（998244353 で割った余り）。

- N, A_i ≤ 10^5

## 考え方

### 最大公約数を、約数の和に

**オイラー関数 φ** には、`g = Σ (d は g の約数) φ(d)` という性質があります。だから、

```
答え = Σ_d φ(d) × (道の上の A が全部 d の倍数である道の、頂点の数の合計)
```

### 1つの d について

A が d の倍数の頂点だけを残すと、木がいくつかのかたまりに分かれます。かたまりの中の全部の道の「頂点の数」の合計は、葉から根へまとめていくと求まります。

- `count[v]` = v の下（v も含む）の頂点の数
- `length[v]` = v からそれぞれの頂点までの道の頂点の数の合計

子 c を親 p に合わせるとき、c 側と p 側の頂点を結ぶ道の合計は、

```
length[p] × count[c] + length[c] × count[p]
```

### 計算の量

頂点は、A の約数の個数（10^5 以下なら最大 128 個）だけ出てきます。最大で1280万回なので、**PyPy** で提出してください。

頂点に、根から近い順の番号を付け直しておくと、「番号の大きい順」に処理するだけで葉から根の順になります。

## 小さい例で確認

入力
```text
3
2 4 3
1 2
2 3
```

出力
```text
9
```

(1,2) は 2×2 = 4、(2,3) は 2×1 = 2、(1,3) は 3×1 = 3 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:N + 1]
    MOD = 998244353
    graph = [[] for _ in range(N)]
    for i in range(N + 1, N + 1 + 2 * (N - 1), 2):
        u, v = data[i] - 1, data[i + 1] - 1
        graph[u].append(v)
        graph[v].append(u)

    # 根から近い順に番号を付け直す
    number = [-1] * N
    number[0] = 0
    order = [0]
    parent = [N] * N  # 新しい番号での親（根の親は N）
    for v in order:
        for to in graph[v]:
            if number[to] < 0:
                number[to] = len(order)
                parent[number[to]] = number[v]
                order.append(to)
    value = [A[v] for v in order] + [1]
    MAX = max(A)
    group = [[] for _ in range(MAX + 1)]  # 値ごとの頂点
    for v in range(N):
        group[value[v]].append(v)

    phi = list(range(MAX + 1))
    for p in range(2, MAX + 1):
        if phi[p] == p:
            for q in range(p, MAX + 1, p):
                phi[q] -= phi[q] // p

    count = [1] * (N + 1)
    length = [1] * (N + 1)
    ans = 0
    for d in range(1, MAX + 1):
        vertices = []
        for m in range(d, MAX + 1, d):
            if group[m]:
                vertices += group[m]
        if len(vertices) < 2:
            continue
        vertices.sort(reverse=True)
        total = 0
        for v in vertices:
            c, s = count[v], length[v]
            count[v] = length[v] = 1  # 次の d のために元にもどす
            p = parent[v]
            if p < N and value[p] % d == 0:
                total += length[p] * c + s * count[p]
                count[p] += c
                length[p] += s + c
        ans += total % MOD * phi[d]
    print(ans % MOD)


main()
```

計算量：O(N × 約数の個数)

## 間違えやすいところ

- d ごとに木全体を見ると `10^5 × 10^5` になります。d の倍数の頂点だけを見ます。

## 覚えておきたいこと

最大公約数の合計は、**φ を使って「d の倍数だけ」の問題**に分ける。
