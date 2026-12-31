# ABC291 E - Find Permutation

[問題ページ](https://atcoder.jp/contests/abc291/tasks/abc291_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：順番が1つに決まるか**

## 問題の要約

1〜N を並べ替えた数列 A について、`A_X < A_Y` という情報が M 個あります。A が1つに決まるか判定し、決まるなら答えてください。

- N, M ≤ 2×10^5

## 考え方

`X → Y` の矢印（X の方が小さい）と考えて、**トポロジカルソート**をします。

「まだ順番の決まっていない頂点で、入ってくる矢印がないもの」を順に取り出します。これが小さい数から順に決まっていきます。

もし、取り出せる頂点が**2つ以上**あるときがあれば、どちらを先にしてもよいので、1つに決まりません。いつも1つだけなら、順番は1つに決まります。

## 小さい例で確認

入力
```text
3 2
3 1
2 3
```

出力
```text
Yes
3 1 2
```

A_2 < A_3 < A_1 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    indegree = [0] * (N + 1)
    for i in range(M):
        x, y = data[2 + 2 * i], data[3 + 2 * i]
        graph[x].append(y)
        indegree[y] += 1
    ready = [v for v in range(1, N + 1) if indegree[v] == 0]
    A = [0] * (N + 1)
    for number in range(1, N + 1):
        if len(ready) != 1:
            print("No")
            return
        v = ready.pop()
        A[v] = number
        for u in graph[v]:
            indegree[u] -= 1
            if indegree[u] == 0:
                ready.append(u)
    print("Yes")
    print(*A[1:])


main()
```

計算量：O(N + M)

## 間違えやすいところ

- 出力するのは「頂点を取り出した順番」ではなく、「頂点 i が何番目か」です。

## 覚えておきたいこと

順番が1つに決まるのは、トポロジカルソートで**いつも候補が1つだけ**のとき。
