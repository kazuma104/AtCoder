# ABC198 E - Unique Color

[問題ページ](https://atcoder.jp/contests/abc198/tasks/abc198_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：道の途中の色の数**

## 問題の要約

色の付いた木があります。頂点 1 から x への道の途中に、x と同じ色の頂点が（x 以外に）ないような x を全部答えてください。

- N ≤ 10^5

## 考え方

頂点 1 から**深さ優先探索（DFS）**を行い、「今通っている道の上にある、色ごとの個数」を持っておきます。

- 頂点に入るとき：同じ色が 0 個なら「よい頂点」。その後、個数を 1 増やす
- 頂点から出るとき：個数を 1 減らす（元に戻す）

再帰が深くなるのを避けるため、スタックを使います。出るときの処理は、`~v`（負の数）を積んでおくことで行います。

## 小さい例で確認

入力
```text
3
1 2 1
1 2
2 3
```

出力
```text
1
2
```

頂点3は、頂点1と同じ色なので、よい頂点ではありません。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
C = [0] + list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

count = [0] * (10**5 + 1)
good = []
parent = [0] * (N + 1)
stack = [1]
while stack:
    v = stack.pop()
    if v < 0:  # 頂点から出る
        count[C[~v]] -= 1
        continue
    if count[C[v]] == 0:
        good.append(v)
    count[C[v]] += 1
    stack.append(~v)
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            stack.append(to)
print("\n".join(map(str, sorted(good))))
```

計算量：O(N log N)

## 間違えやすいところ

- 出るときに個数を戻さないと、別の枝の色まで数えてしまいます。

## 覚えておきたいこと

根からの道の情報は、**入るときに足し、出るときに戻す**。
