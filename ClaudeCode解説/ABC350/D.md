# ABC350 D - New Friends

[問題ページ](https://atcoder.jp/contests/abc350/tasks/abc350_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：かたまりごとに、全員が友達になる**

## 問題の要約

N 人の間に M 組の友達関係があります。「X と Y が友達、Y と Z が友達で、X と Z が友達でないとき、X と Z を友達にする」という操作を、最大で何回できますか。

- N, M ≤ 2×10^5

## 考え方

友達関係でつながったかたまりの中では、操作を続けると、最後には**全員が友達**になります（まだ友達でない2人がいれば、その間の道の上に、必ず操作できる3人がいる）。

違うかたまりの人とは、友達になれません。

人数 n のかたまりでは、組は `n (n − 1) / 2` 個なので、全部のかたまりの合計から、最初の M 組を引いたものが答えです。

かたまりの人数は、UnionFind で数えます。

## 小さい例で確認

入力
```text
4 3
1 2
2 3
1 4
```

出力
```text
3
```

4人のかたまりなので 6 組。6 − 3 = 3 回です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    parent = list(range(N + 1))
    size = [1] * (N + 1)

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for i in range(2, 2 + 2 * M, 2):
        a, b = find(data[i]), find(data[i + 1])
        if a != b:
            parent[a] = b
            size[b] += size[a]
    total = sum(size[v] * (size[v] - 1) // 2 for v in range(1, N + 1) if parent[v] == v)
    print(total - M)


main()
```

計算量：O(N + M)

## 間違えやすいところ

- 1回の操作で増える友達関係は、1組だけです。

## 覚えておきたいこと

「友達の友達を友達にする」は、**つながったかたまりが全部つながるまで**続く。
