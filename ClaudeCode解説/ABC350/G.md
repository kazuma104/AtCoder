# ABC350 G - Mediator

[問題ページ](https://atcoder.jp/contests/abc350/tasks/abc350_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい方の親を付けかえて、根のある木を保つ**

## 問題の要約

最初は辺のない N 頂点のグラフに、「u と v をつなぐ（違うかたまり同士）」「u と v の両方の隣にある頂点を答える（なければ 0）」を Q 回行ってください。質問は、前の答えを使わないと分からない形で与えられます。

- N, Q ≤ 10^5

## 考え方

グラフはいつも森（輪のない木の集まり）です。木に根を決めて、それぞれの頂点の**親**だけを持っておきます。

### 質問

u と v の両方の隣にある頂点 w は、次のどれかです。

- u と v の親が同じ → その親
- u の親の親が v → u の親
- v の親の親が u → v の親

どれでもなければ 0 です。O(1) で答えられます。

### つなぐ

u と v をつなぐとき、頂点の少ない方の木（u の方とする）の根を、**u に変えて**から、u の親を v にします。

根を変えるには、u から元の根までの道の上で、親子の向きを逆にするだけです。道の長さは、小さい方の木の大きさ以下です。「小さい方だけを動かす」ので、合計は O(N log N) です。

木の大きさは、UnionFind で管理します。

## 小さい例で確認

入力
```text
2 1
1 0 0
```

出力
```text
0
```

質問1回だけの例です。復号すると、頂点 1 と 1 についての質問になり、辺がないので 0 です。

## コード

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    N, Q = int(data[0]), int(data[1])
    MOD = 998244353
    group = list(range(N + 1))  # UnionFind
    size = [1] * (N + 1)
    parent = [0] * (N + 1)  # 木の親（根は 0）

    def find(v):
        while group[v] != v:
            group[v] = group[group[v]]
            v = group[v]
        return v

    out = []
    x = 0
    for q in range(2, 2 + 3 * Q, 3):
        k = 1 + x
        t = int(data[q]) * k % MOD % 2
        u = int(data[q + 1]) * k % MOD % N + 1
        v = int(data[q + 2]) * k % MOD % N + 1
        if t == 0:
            a, b = find(u), find(v)
            if size[a] > size[b]:
                a, b = b, a
                u, v = v, u
            group[a] = b
            size[b] += size[a]
            # u を根にする（道の上の親子を逆にする）
            before, now = v, u
            while now:
                parent[now], before, now = before, now, parent[now]
        else:
            pu, pv = parent[u], parent[v]
            if pu and pu == pv:
                x = pu
            elif pu and parent[pu] == v:
                x = pu
            elif pv and parent[pv] == u:
                x = pv
            else:
                x = 0
            out.append(x)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log N + Q)

## 間違えやすいところ

- 根の親は 0 です。両方の親が 0 のときに、「同じ親」と間違えないようにします。

## 覚えておきたいこと

木をつないでいく問題は、**小さい方の木の根を付けかえる**と、全体で O(N log N)。
