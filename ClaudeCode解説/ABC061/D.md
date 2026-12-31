# ABC061 D - Score Attack

[問題ページ](https://atcoder.jp/contests/abc061/tasks/abc061_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ベルマン・フォード法**

## 問題の要約

一方通行の辺（点数 c、負もある）をたどって、頂点 1 から N へ行きます。同じ辺を何度通ってもよいとき、点数の最大値を求めてください。いくらでも大きくできるなら `inf` です。

- N ≤ 1000、M ≤ 2000

## 考え方

### 最長の道 = 符号を変えた最短の道

点数の最大なので、「大きい方に更新する」ように変えたベルマン・フォード法を使います。負の辺があるため、ダイクストラ法は使えません。

### いくらでも大きくできる場合

一周すると点数が増える閉路があれば、何度も回れます。ただし、それが意味を持つのは、次の両方が成り立つときだけです。

- 頂点 1 から、その閉路に行ける
- その閉路から、頂点 N に行ける

そこで、**1 から行けて、N へ行ける頂点**だけを残します。

### 判定

同じ頂点を2回通らない道は、最大 N−1 本の辺でできています。だから、N−1 回の更新で全部の点数が決まるはずです。**N 回目にも更新が起きたら**、増える閉路があるということなので `inf` です。

## 小さい例で確認

入力
```text
3 3
1 2 4
2 3 3
1 3 5
```

出力
```text
7
```

1→2→3 で 7 点、1→3 で 5 点です。

## コード

```python
N, M = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(M)]


def reachable(start, pairs):
    # start から行ける頂点の集合
    graph = [[] for _ in range(N + 1)]
    for a, b in pairs:
        graph[a].append(b)
    seen = {start}
    stack = [start]
    while stack:
        v = stack.pop()
        for u in graph[v]:
            if u not in seen:
                seen.add(u)
                stack.append(u)
    return seen


from_1 = reachable(1, [(a, b) for a, b, c in edges])
to_N = reachable(N, [(b, a) for a, b, c in edges])  # 逆向きにたどる
useful = from_1 & to_N
edges = [(a, b, c) for a, b, c in edges if a in useful and b in useful]

INF = float("inf")
score = [-INF] * (N + 1)
score[1] = 0
for i in range(N):
    updated = False
    for a, b, c in edges:
        if score[a] + c > score[b]:
            score[b] = score[a] + c
            updated = True
    if not updated:
        break

# N 回目にも更新が起きたなら、いくらでも増やせる
print("inf" if updated else score[N])
```

計算量：O(NM)

## 間違えやすいところ

- 増える閉路があっても、そこから N へ行けなければ `inf` ではありません。

## 覚えておきたいこと

負の辺がある最短・最長路は**ベルマン・フォード法**。N 回目の更新で閉路を見つける。
