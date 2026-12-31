# ABC351 G - Hash on Tree

[問題ページ](https://atcoder.jp/contests/abc351/tasks/abc351_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重い子の道に沿った「掛けて足す」を合成する**

## 問題の要約

根のある木で、`f(葉) = A`、`f(葉でない頂点) = A + （子の f の積）` とします。「A_v を x に変えて、f(根) を答える」を Q 回行ってください（mod 998244353）。

- N, Q ≤ 2×10^5

## 考え方

A_v を変えると、v から根までの全部の f が変わります。木が一直線だと、毎回 N 個の計算になってしまいます。

### 重い子に分ける（HL 分解）

それぞれの頂点の子のうち、部分木が一番大きいものを「**重い子**」とします。重い子だけをたどる道に沿って見ると、

```
f(v) = A_v + （軽い子の f の積） × f(重い子)
```

で、これは f(重い子) に対する「**掛けて足す**」計算です。「掛けて足す」は合成しても「掛けて足す」なので、道ごとに**セグメント木**を作れば、1か所が変わっても、道の一番上の f がすぐに分かります。

### 軽い子の積

軽い子の f が変わったときは、その親の「軽い子の積」を直します。0 があると割り算ができないので、ここも、子を並べた**セグメント木**（積）を使います。

どの頂点からも、根までに通る軽い辺は log N 本以下なので、1回の変更は O(log² N) です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 2
1 1
3 5 1
3 4
2 1
```

出力
```text
23
7
```

3 + 5 × 4 = 23、3 + 1 × 4 = 7 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    MOD = 998244353
    parent = [0, 0] + data[2:1 + N]
    A = [0] + data[1 + N:1 + 2 * N]
    size = [1] * (N + 1)
    heavy = [0] * (N + 1)
    for v in range(N, 1, -1):
        p = parent[v]
        size[p] += size[v]
        if heavy[p] == 0 or size[v] > size[heavy[p]]:
            heavy[p] = v
    # 軽い子の積のセグメント木。頂点 p の木は、番号 l_start[p] から
    light = [0] * (N + 1)  # 軽い子の個数
    leaf = [0] * (N + 1)  # v が軽い子のとき、親の木の中での番号
    for v in range(2, N + 1):
        p = parent[v]
        if heavy[p] != v:
            leaf[v] = light[p]
            light[p] += 1
    l_start = [0] * (N + 2)
    for v in range(1, N + 1):
        l_start[v + 1] = l_start[v] + 2 * light[v]
    L = [1] * (l_start[N + 1] + 2)
    for v in range(2, N + 1):
        if heavy[parent[v]] != v:
            leaf[v] += light[parent[v]]
    # 重い子の道のセグメント木
    top = [0] * (N + 1)
    place = [0] * (N + 1)  # 道の上での番号 + 木の大きさ
    start = [0] * (N + 1)  # 道の木の始まり（top ごと）
    mul = []
    add = []
    chains = []
    for v in range(1, N + 1):
        if v > 1 and heavy[parent[v]] == v:
            continue
        chain = []
        u = v
        while u:
            chain.append(u)
            u = heavy[u]
        n = 1
        while n < len(chain):
            n *= 2
        start[v] = len(mul)
        mul += [1] * (2 * n)
        add += [0] * (2 * n)
        for i, u in enumerate(chain):
            top[u] = v
            place[u] = n + i
        chains.append((v, chain, n))

    def product(v):  # 軽い子の積
        return L[l_start[v] + 1] if light[v] else 1

    # 番号の大きい道から計算する（子の番号は親より大きい）
    for v, chain, n in reversed(chains):
        for u in reversed(chain):
            s, c = l_start[u], light[u]
            for i in range(c - 1, 0, -1):
                L[s + i] = L[s + 2 * i] * L[s + 2 * i + 1] % MOD
        s = start[v]
        for i, u in enumerate(chain):
            mul[s + n + i] = product(u) if heavy[u] else 0
            add[s + n + i] = A[u]
        for i in range(n - 1, 0, -1):
            l, r = s + 2 * i, s + 2 * i + 1
            mul[s + i] = mul[l] * mul[r] % MOD
            add[s + i] = (add[l] + mul[l] * add[r]) % MOD
        if v > 1:
            L[l_start[parent[v]] + leaf[v]] = add[s + 1]

    out = []
    for q in range(1 + 2 * N, 1 + 2 * N + 2 * Q, 2):
        v, x = data[q], data[q + 1]
        s = start[top[v]]
        add[s + place[v]] = x
        while True:
            # 道の木を直す
            i = place[v] >> 1
            while i:
                l, r = s + 2 * i, s + 2 * i + 1
                mul[s + i] = mul[l] * mul[r] % MOD
                add[s + i] = (add[l] + mul[l] * add[r]) % MOD
                i >>= 1
            t = top[v]
            if t == 1:
                break
            # 親の、軽い子の積を直す
            p = parent[t]
            b = l_start[p]
            i = leaf[t]
            L[b + i] = add[s + 1]
            i >>= 1
            while i:
                L[b + i] = L[b + 2 * i] * L[b + 2 * i + 1] % MOD
                i >>= 1
            v = p
            s = start[top[v]]
            mul[s + place[v]] = L[b + 1]
        out.append(add[start[1] + 1])
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q log² N)

## 間違えやすいところ

- 積から1つを取りかえるとき、割り算を使うと、0 が入っている場合に困ります。

## 覚えておきたいこと

木の DP の値を何度も変えるときは、**HL 分解 + セグメント木**（重い子の道に沿って合成する）。
