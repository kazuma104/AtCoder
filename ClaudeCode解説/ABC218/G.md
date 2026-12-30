# ABC218 G - Game on Tree 2

[問題ページ](https://atcoder.jp/contests/abc218/tasks/abc218_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：木の上のゲームと中央値**

## 問題の要約

木の頂点に偶数が書かれています。頂点 1 から、2人が交互に、まだ訪れていない隣の頂点へ駒を動かします。先手は「訪れた数の中央値」を最大に、後手は最小にします。最善のときの中央値を求めてください。

- N ≤ 10^5

## 考え方

木なので、駒は根（頂点 1）から葉へ下りていくだけで、葉で終わります。

### 1. 葉ごとの中央値

深さ優先探索で木をまわりながら、「根から今の頂点までの数」を持っておきます。

- 頂点に入るときに数を加え、出るときに取り除く
- 葉に着いたら、中央値を求める

これは、「値ごとの個数」を **BIT** で持てばできます。k 番目に小さい数は、BIT の上を大きい幅から順に進んで見つけられます。

### 2. ゲームの結果

葉から根へ向かって計算します。深さが偶数の頂点は先手の番なので子の**最大**、奇数なら後手の番なので子の**最小**をとります。

## 小さい例で確認

入力
```text
3
2 4 8
1 2
1 3
```

出力
```text
5
```

先手は頂点3へ動かし、2 と 8 の平均の 5 になります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = [0] + data[1:N + 1]
    values = sorted(set(A[1:]))
    rank = {a: i for i, a in enumerate(values, 1)}
    graph = [[] for _ in range(N + 1)]
    for i in range(N + 1, 3 * N - 1, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)

    SIZE = len(values)
    TOP = 1 << SIZE.bit_length()
    tree = [0] * (SIZE + 1)

    def change(x, d):
        while x <= SIZE:
            tree[x] += d
            x += x & -x

    def kth(k):  # k 番目に小さい数
        x = 0
        step = TOP
        while step:
            if x + step <= SIZE and tree[x + step] < k:
                x += step
                k -= tree[x]
            step >>= 1
        return values[x]

    parent = [0] * (N + 1)
    depth = [0] * (N + 1)
    depth[1] = 1
    result = [0] * (N + 1)
    order = []
    stack = [1]
    while stack:
        v = stack.pop()
        if v < 0:  # 頂点から出る
            change(rank[A[~v]], -1)
            continue
        order.append(v)
        change(rank[A[v]], 1)
        stack.append(~v)
        leaf = True
        for to in graph[v]:
            if to != parent[v]:
                leaf = False
                parent[to] = v
                depth[to] = depth[v] + 1
                stack.append(to)
        if leaf:
            d = depth[v]
            result[v] = (kth((d + 1) // 2) + kth(d // 2 + 1)) // 2

    for v in reversed(order[1:]):
        p = parent[v]
        if result[p] == 0:
            result[p] = result[v]
        elif depth[p] % 2 == 1:  # 先手の番
            result[p] = max(result[p], result[v])
        else:
            result[p] = min(result[p], result[v])
    print(result[1])


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 個数が偶数のときは、真ん中の2つの平均です。どちらも偶数なので、平均は整数になります。

## 覚えておきたいこと

木の道にある数の中央値は、**入るときに足し、出るときに引く BIT**。
