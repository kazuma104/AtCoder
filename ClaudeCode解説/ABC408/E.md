# ABC408 E - Minimum OR Path

[問題ページ](https://atcoder.jp/contests/abc408/tasks/abc408_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上の桁から、使わなくて済むか試す**

## 問題の要約

グラフの辺に数が付いています。頂点 1 から N への道の、辺の数の OR の最小を求めてください。

- N, M ≤ 2×10^5、w < 2^30

## 考え方

2進数の上の桁から順に、「この桁を 0 にできるか」を決めます。上の桁が 0 になる方が、下の桁が全部 1 になるより小さいからです。

桁 b を 0 にできるのは、「桁 b が 1 の辺を使わずに、1 から N へ行ける」ときです。**UnionFind** で、残っている辺のうち桁 b が 0 の辺だけをつなぎ、1 と N がつながるか調べます。

- つながる：桁 b が 1 の辺を全部捨てて、次の桁へ
- つながらない：答えの桁 b を 1 にして、辺はそのまま

30 桁それぞれで、つなぎ直します。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 5
1 2 1
1 3 4
2 3 2
2 4 4
3 4 3
```

出力
```text
3
```

1 → 2 → 3 → 4 で 1 | 2 | 3 = 3 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    edges = list(zip(data[2::3], data[3::3], data[4::3]))
    ans = 0
    for b in range(29, -1, -1):
        parent = list(range(N + 1))

        def find(v):
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            return v

        for u, v, w in edges:
            if not w >> b & 1:
                u, v = find(u), find(v)
                if u != v:
                    parent[u] = v
        if find(1) == find(N):
            edges = [e for e in edges if not e[2] >> b & 1]
        else:
            ans |= 1 << b
    print(ans)


main()
```

計算量：O(30 (N + M) log N)

## 間違えやすいところ

- OR はダイクストラ法では求められません（途中で大きくても、最後は同じになることがある）。

## 覚えておきたいこと

OR や XOR の最小は、**上の桁から1つずつ決める**。
