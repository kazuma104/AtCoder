# ABC477 G - Frequency Query on Tree

[問題ページ](https://atcoder.jp/contests/abc477/tasks/abc477_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：木の道を列の区間に直し、Mo の方法で動かす**

## 問題の要約

N 頂点の木の頂点に、整数 x_i が書かれています。質問 (s, t, a, b) ごとに、「s から t への道の上に、a 個以上 b 個以下ある整数」の種類の数を答えてください。

- N, Q ≤ 2×10^5

## 考え方

### 個数の数え方

整数ごとの個数 f を持ち、さらに、

```
G[c] = 個数が c 以上の、整数の種類の数
```

を持ちます。個数が f から f + 1 になると、`G[f + 1]` が 1 増えるだけです。だから、1つ加える・取り除くのは O(1) で、答えは `G[a] − G[b + 1]` です。

### 道を区間に直す

木を深さ優先探索で回り、頂点に入るときと出るときに、頂点を1回ずつ書いた列（長さ 2N）を作ります。

s に先に入るとして、「s から出る所（s が t の先祖なら、s に入った次）」から「t に入る所」までの区間を見ると、**1回だけ出てくる頂点**が、ちょうど道の上の頂点です（2頂点の一番近い共通の先祖だけは、入らないので別に足す）。

だから、区間に頂点が入るたびに、「加える / 取り除く」を切りかえればよいです。

### Mo の方法

質問を、区間の左はしのブロック順、同じブロックの中では右はしの順（ブロックごとに逆の向き）に並べ、前の区間から少しずつ動かします。動く回数は、全部で 2 億回くらいです。

if を使わず、足す数を計算で決めると、速くなります。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 2
1 2 1 1
1 2
2 3
2 4
3 4 2 2
1 3 1 1
```

出力
```text
1
1
```

3 - 2 - 4 では、1 が 2 個、2 が 1 個です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    X = data[2:2 + N]
    graph = [[] for _ in range(N)]
    p = 2 + N
    for i in range(p, p + 2 * N - 2, 2):
        u, v = data[i] - 1, data[i + 1] - 1
        graph[u].append(v)
        graph[v].append(u)
    p += 2 * N - 2
    parent = [-1] * N
    order = [0]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    size = [1] * N
    for v in reversed(order[1:]):
        size[parent[v]] += size[v]
    # 入る場所と出る場所、重い道の一番上（共通の先祖を求めるため）
    enter = [0] * N
    leave = [0] * N
    top = [0] * N
    tour = [0] * (2 * N)
    for v in order:
        leave[v] = enter[v] + 2 * size[v] - 1
        tour[enter[v]] = tour[leave[v]] = v
        k = enter[v] + 1
        big = -1
        for u in graph[v]:
            if u != parent[v]:
                enter[u] = k
                k += 2 * size[u]
                top[u] = u
                if big < 0 or size[u] > size[big]:
                    big = u
        if big >= 0:
            top[big] = top[v]

    B = max(1, int(2 * N * (3 / Q) ** 0.5))
    left, right, common = [0] * Q, [0] * Q, [0] * Q
    keys = []
    for q in range(Q):
        s, t = data[p + 4 * q] - 1, data[p + 4 * q + 1] - 1
        if enter[s] > enter[t]:
            s, t = t, s
        r = enter[t] + 1
        l = leave[s] if leave[s] < enter[t] else enter[s] + 1
        while top[s] != top[t]:
            if enter[top[s]] > enter[top[t]]:
                s = parent[top[s]]
            else:
                t = parent[top[t]]
        common[q] = s if enter[s] < enter[t] else t
        left[q], right[q] = l, r
        k = l // B
        keys.append((k << 20 | (r if k % 2 == 0 else 1048575 - r)) << 20 | q)
    keys.sort()

    number = [X[v] for v in tour]
    on = [0] * N
    f = [0] * (N + 1)
    G = [0] * (N + 3)
    ans = [0] * Q
    l = r = 0
    for key in keys:
        q = key & 1048575
        a, b = left[q], right[q]
        while l > a:
            l -= 1
            v = tour[l]
            x = number[l]
            o = on[v]
            on[v] = 1 - o
            c = f[x]
            f[x] = c + 1 - 2 * o
            G[c + 1 - o] += 1 - 2 * o
        while r < b:
            v = tour[r]
            x = number[r]
            r += 1
            o = on[v]
            on[v] = 1 - o
            c = f[x]
            f[x] = c + 1 - 2 * o
            G[c + 1 - o] += 1 - 2 * o
        while l < a:
            v = tour[l]
            x = number[l]
            l += 1
            o = on[v]
            on[v] = 1 - o
            c = f[x]
            f[x] = c + 1 - 2 * o
            G[c + 1 - o] += 1 - 2 * o
        while r > b:
            r -= 1
            v = tour[r]
            x = number[r]
            o = on[v]
            on[v] = 1 - o
            c = f[x]
            f[x] = c + 1 - 2 * o
            G[c + 1 - o] += 1 - 2 * o
        # 共通の先祖の分を足して答える
        c = f[X[common[q]]] + 1
        low, high = data[p + 4 * q + 2], data[p + 4 * q + 3] + 1
        ans[q] = G[low] - G[high] + (c == low) - (c == high)
    print("\n".join(map(str, ans)))


main()
```

計算量：O(N √Q)

## 間違えやすいところ

- 共通の先祖は、区間には入っていません。答えるときだけ足します。

## 覚えておきたいこと

「c 個以上の種類の数」を持てば、**個数の範囲の質問が引き算1回**。木の道は、入る・出るの列の区間。
