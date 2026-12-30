# ABC345 F - Many Lamps

[問題ページ](https://atcoder.jp/contests/abc345/tasks/abc345_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全域木の葉から、1つずつつけていく**

## 問題の要約

N 個の頂点にランプがあり、最初は全部消えています。辺を選ぶと、両端のランプのついている・消えているが入れかわります。ちょうど K 個つけられるか判定し、できるなら選ぶ辺を答えてください。

- N, M ≤ 2×10^5

## 考え方

1回の操作で、ついている個数は `+2, 0, −2` のどれかだけ変わります。だから、K は**偶数**でなければなりません。

また、1つのつながったかたまりの中でも、つく個数は偶数です。頂点が n 個のかたまりでは、最大で「n 以下の一番大きい偶数」個つけられます。

### つける方法

かたまりの中で木（全域木）を作り、**葉の方から順に**見ていきます。頂点 v（根以外）が消えていたら、親との辺を選びます。すると v がつき、親は入れかわります。

これを続けると、根以外の全部がつきます。根は、個数が偶数になるようについたり消えたりします。

### ちょうど K 個で止める

1回の操作は、「消えている v をつける」ので、個数は `+2`（親も消えていた）か `0`（親はついていた）だけ変わります。減ることはないので、**K 個になったところで止めれば**よいです。

全部のかたまりで終わっても K 個にならなければ、No です。

## 小さい例で確認

入力
```text
5 5 4
1 2
1 3
2 4
3 5
2 5
```

出力
```text
（省略）答えは何通りもあります。例：3 1 3 4 の順に辺を選ぶなど
```

最後についているランプが、ちょうど 4 個になればよいです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    if K % 2 == 1:
        print("No")
        return
    graph = [[] for _ in range(N + 1)]
    for e in range(1, M + 1):
        u, v = data[2 * e + 1], data[2 * e + 2]
        graph[u].append((v, e))
        graph[v].append((u, e))
    parent = [0] * (N + 1)
    edge = [0] * (N + 1)  # 親との辺の番号（根は 0）
    seen = [False] * (N + 1)
    order = []
    for s in range(1, N + 1):
        if seen[s]:
            continue
        seen[s] = True
        stack = [s]
        while stack:
            v = stack.pop()
            order.append(v)
            for u, e in graph[v]:
                if not seen[u]:
                    seen[u] = True
                    parent[u] = v
                    edge[u] = e
                    stack.append(u)
    on = [False] * (N + 1)
    count = 0
    ans = []
    for v in reversed(order):  # 葉の方から
        if count == K:
            break
        if edge[v] and not on[v]:
            p = parent[v]
            on[v] = True
            if not on[p]:
                count += 2
            on[p] = not on[p]
            ans.append(edge[v])
    if count == K:
        print("Yes")
        print(len(ans))
        print(*ans)
    else:
        print("No")


main()
```

計算量：O(N + M)

## 間違えやすいところ

- K = 0 のときは、1回も操作しません。

## 覚えておきたいこと

「両端が変わる」操作は、**木の葉から順に**決めると、1つずつ確定できる。
