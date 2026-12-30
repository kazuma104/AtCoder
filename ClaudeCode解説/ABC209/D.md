# ABC209 D - Collision

[問題ページ](https://atcoder.jp/contests/abc209/tasks/abc209_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：距離の偶奇だけ**

## 問題の要約

木の2つの町から、2人が同じ速さで相手の町へ向かいます。町で出会うか、道路の途中で出会うかを答えてください。

- N, Q ≤ 10^5

## 考え方

2人の間の距離が

- **偶数** → ちょうど真ん中に町がある → `Town`
- **奇数** → 真ん中は道路の途中 → `Road`

です。必要なのは距離の偶奇だけです。

根からの深さを depth とすると、c と d の距離は `depth[c] + depth[d] − 2 × (共通部分)` です。2倍の部分は偶数なので、**深さの偶奇が同じ**なら距離は偶数です。

## 小さい例で確認

入力
```text
3 2
1 2
2 3
1 3
1 2
```

出力
```text
Town
Road
```

1 と 3 の距離は 2、1 と 2 の距離は 1 です。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

depth = [-1] * (N + 1)
depth[1] = 0
stack = [1]
while stack:
    v = stack.pop()
    for to in graph[v]:
        if depth[to] < 0:
            depth[to] = depth[v] + 1
            stack.append(to)

for _ in range(Q):
    c, d = map(int, input().split())
    print("Town" if (depth[c] + depth[d]) % 2 == 0 else "Road")
```

計算量：O(N + Q)

## 間違えやすいところ

- 質問ごとに距離を計算すると、最大で100億回になります。

## 覚えておきたいこと

木の距離の**偶奇**は、深さの偶奇だけで分かる。
