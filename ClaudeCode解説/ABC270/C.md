# ABC270 C - Simple path

[問題ページ](https://atcoder.jp/contests/abc270/tasks/abc270_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：終点からの親をたどる**

## 問題の要約

木の上で、頂点 X から Y への道の上の頂点を、順に出力してください。

- N ≤ 2×10^5

## 考え方

**Y から**幅優先探索（または深さ優先探索）をして、「どの頂点から来たか」を `parent` に記録します。

parent は「Y に1歩近い頂点」なので、X から順に parent をたどると、X から Y への道がそのままの順番で出てきます。

（X から探索すると、道が逆の順番になるので、最後にひっくり返す必要があります。）

## 小さい例で確認

入力
```text
5 4 3
1 2
1 3
2 4
2 5
```

出力
```text
4 2 1 3
```

4 → 2 → 1 → 3 です。

## コード

```python
import sys
input = sys.stdin.readline

N, X, Y = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
parent = [0] * (N + 1)
parent[Y] = -1
queue = [Y]
for v in queue:
    for to in graph[v]:
        if parent[to] == 0:
            parent[to] = v
            queue.append(to)
path = []
v = X
while v != -1:
    path.append(v)
    v = parent[v]
print(*path)
```

計算量：O(N)

## 間違えやすいところ

- 再帰で深さ優先探索をすると、一直線の木で深くなりすぎることがあります。

## 覚えておきたいこと

道の復元は、**「どこから来たか」を記録して、逆からたどる**。
