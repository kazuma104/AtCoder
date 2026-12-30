# ABC441 D - Paid Walk

[問題ページ](https://atcoder.jp/contests/abc441/tasks/abc441_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：道の数が 4^10 しかないので、全部たどる**

## 問題の要約

有向グラフで、頂点 1 からちょうど L 回辺を通り、コストの合計が S 以上 T 以下になるような行き先の頂点を、全部求めてください。どの頂点からも、出る辺は 4 本以下です。

- N, M ≤ 2×10^5、L ≤ 10

## 考え方

1つの頂点から出る辺は 4 本以下なので、L 回の道は `4^10 = 約 105 万` 通りしかありません。全部たどれます。

「今いる頂点と、コストの合計」の組の一覧を、1回ずつ進めます。合計が T をこえたものは捨て、同じ組は1つにまとめます（集合を使う）。

L 回の後、合計が S 以上の頂点を集めて、小さい順に出力します。

## 小さい例で確認

入力
```text
4 5 2 3 5
1 2 1
1 3 2
2 4 2
3 4 4
3 2 1
```

出力
```text
2 4
```

1→2→4 が 3、1→3→2 が 3 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, L, S, T = data[:5]
    graph = [[] for _ in range(N + 1)]
    for i in range(5, 5 + 3 * M, 3):
        graph[data[i]].append((data[i + 1], data[i + 2]))
    now = {(1, 0)}
    for _ in range(L):
        now = {(u, c + w) for v, c in now for u, w in graph[v] if c + w <= T}
    print(*sorted({v for v, c in now if c >= S}))


main()
```

計算量：O(4^L + N + M)

## 間違えやすいところ

- 同じ頂点でも、コストが違うものは、別々に持たなければなりません。

## 覚えておきたいこと

制約が小さい数（ここでは 4 と 10）があったら、**全部で何通りか**をまず計算する。
