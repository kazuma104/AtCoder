# ABC266 F - Well-defined Path Queries on a Namori

[問題ページ](https://atcoder.jp/contests/abc266/tasks/abc266_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：輪を通るかどうか**

## 問題の要約

N 頂点 N 辺のつながったグラフで、頂点 x から y への単純パス（同じ頂点を2度通らない道）が1つだけかを答えてください（質問は Q 個）。

- N, Q ≤ 2×10^5

## 考え方

N 頂点 N 辺でつながっているグラフは、**輪が1つだけ**あり、輪の頂点から木が生えている形です。

- x と y が、**同じ**輪の頂点から生えた木にある → 輪を通らないので、道は1つだけ
- 違う木にある → 輪を右回りと左回りの2通りで行けるので、1つではない

### 輪と木の見つけ方

1. 次数1の頂点（葉）を取り除く。隣の次数が減って1になったら、それも取り除く。これを繰り返すと、**輪だけが残る**
2. 取り除いた頂点は、「取り除いたときに残っていた隣の頂点」と同じ木に入る。取り除いた**逆の順番**に、輪の頂点の番号を伝えていく

## 小さい例で確認

入力
```text
5
1 2
2 3
1 3
3 4
4 5
2
3 5
2 4
```

出力
```text
Yes
No
```

輪は 1, 2, 3 で、4 と 5 は 3 から生えています。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 1 + 2 * N, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    degree = [len(g) for g in graph]
    parent = [0] * (N + 1)  # 取り除いたときに残っていた隣
    removed = [False] * (N + 1)
    order = [v for v in range(1, N + 1) if degree[v] == 1]
    for v in order:
        removed[v] = True
        for to in graph[v]:
            if not removed[to]:
                parent[v] = to
                degree[to] -= 1
                if degree[to] == 1:
                    order.append(to)
    root = list(range(N + 1))  # どの輪の頂点から生えているか
    for v in reversed(order):
        root[v] = root[parent[v]]
    q = data[1 + 2 * N]
    queries = data[2 + 2 * N:]
    out = []
    for i in range(0, 2 * q, 2):
        out.append("Yes" if root[queries[i]] == root[queries[i + 1]] else "No")
    print("\n".join(out))


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- x と y が両方とも輪の上にあるときも、違う頂点なら道は2つです。

## 覚えておきたいこと

N 頂点 N 辺のつながったグラフは、**輪1つ + 木**。葉から取り除けば輪が残る。
