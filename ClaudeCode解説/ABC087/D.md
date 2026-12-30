# ABC087 D - People on a Line

[問題ページ](https://atcoder.jp/contests/abc087/tasks/arc090_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：グラフで位置を決める**

## 問題の要約

「人 R は人 L より D だけ右にいる」という情報が M 個あります。全部と矛盾しない位置があるか判定してください。

- N ≤ 10^5、M ≤ 2×10^5

## 考え方

人を頂点、情報を辺とします。L から R へは `+D`、R から L へは `−D` です。

つながっている人の中から1人を選んで、位置を 0 とします。すると、辺をたどって、ほかの人の位置が次々に決まります。

最後に、**全部の情報**について `x[R] − x[L] = D` が成り立つか確認します。1つでも違えば矛盾です。

グループごとの広がりは、最大で `10^4 × 10^5 = 10^9` なので、位置の範囲（0 以上 10^9 以下）に必ず収まります。

## 小さい例で確認

入力
```text
3 3
1 2 1
2 3 1
1 3 3
```

出力
```text
No
```

1を0とすると、2は1、3は2です。3つ目の情報では3のはずなので、矛盾です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
info = [tuple(map(int, input().split())) for _ in range(M)]
graph = [[] for _ in range(N + 1)]
for L, R, D in info:
    graph[L].append((R, D))
    graph[R].append((L, -D))

x = [None] * (N + 1)
for start in range(1, N + 1):
    if x[start] is None:
        x[start] = 0  # グループの基準
        stack = [start]
        while stack:
            v = stack.pop()
            for u, d in graph[v]:
                if x[u] is None:
                    x[u] = x[v] + d
                    stack.append(u)

print("Yes" if all(x[R] - x[L] == D for L, R, D in info) else "No")
```

計算量：O(N + M)

## 間違えやすいところ

- 全員がつながっているとは限りません。グループごとに基準を決めます。
- M = 0 のこともあります。

## 覚えておきたいこと

「差」の情報は、**1人を 0 に決めて**、グラフをたどる。
