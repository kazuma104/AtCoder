# ABC404 C - Cycle Graph?

[問題ページ](https://atcoder.jp/contests/abc404/tasks/abc404_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部の次数が 2 で、1つにつながっている**

## 問題の要約

グラフが、N 頂点全部を1周する1つの輪（サイクルグラフ）かどうかを判定してください。

- N, M ≤ 2×10^5

## 考え方

1つの輪では、どの頂点にもちょうど2本の辺がつながっています。逆に、全部の次数が 2 なら、グラフは輪の集まりです。

だから、

- 全部の頂点の次数が 2
- 頂点 1 から、全部の頂点に行ける（輪が1つだけ）

の両方が成り立てば `Yes` です。

## 小さい例で確認

入力
```text
4 4
2 4
3 1
4 1
2 3
```

出力
```text
Yes
```

1 − 3 − 2 − 4 − 1 と1周します。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)
ok = all(len(g) == 2 for g in graph[1:])
if ok:
    seen = [False] * (N + 1)
    seen[1] = True
    queue = [1]
    for v in queue:
        for u in graph[v]:
            if not seen[u]:
                seen[u] = True
                queue.append(u)
    ok = len(queue) == N
print("Yes" if ok else "No")
```

計算量：O(N + M)

## 間違えやすいところ

- 次数が全部 2 でも、輪が2つ以上に分かれていることがあります。

## 覚えておきたいこと

輪の判定は、**次数が全部 2 と、つながっていること**。
