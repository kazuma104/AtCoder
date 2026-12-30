# ABC412 D - Make 2-Regular Graph

[問題ページ](https://atcoder.jp/contests/abc412/tasks/abc412_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部の次数が 2 のグラフを、全部作ってくらべる**

## 問題の要約

N 頂点の単純なグラフの辺を、加えたり消したりして、全部の頂点の次数を 2 にします。操作の回数の最小を求めてください。

- N ≤ 8

## 考え方

目標のグラフを決めれば、操作の回数は、「違っている辺の数」です。

```
（今の辺の数 M） + （目標の辺の数 N） − 2 × （両方にある辺の数）
```

そこで、全部の次数が 2 のグラフを、**深さ優先探索**で全部作ります。次数が 2 未満の一番小さい頂点 v を選び、「v と、v より大きい頂点 u」を結ぶ辺を加えていきます。同じ v から2本出すときは、u を大きい順に選んでいけば、同じグラフを何回も作らずに済みます。

N = 8 でも、できるグラフは 3507 通りだけです。

## 小さい例で確認

入力
```text
5 4
1 2
1 5
2 4
4 5
```

出力
```text
3
```

4−5 の辺を消して、3−4 と 3−5 を加えると、1周の輪になります。

## コード

```python
N, M = map(int, input().split())
have = [[0] * N for _ in range(N)]
for _ in range(M):
    a, b = map(int, input().split())
    have[a - 1][b - 1] = have[b - 1][a - 1] = 1
degree = [0] * N
best = 0  # 今のグラフと、両方にある辺の数の最大


def dfs(v, start, common):  # v と結ぶ相手は、start 以後から選ぶ
    global best
    while v < N and degree[v] == 2:
        v += 1
        start = v + 1
    if v == N:
        best = max(best, common)
        return
    for u in range(start, N):
        if degree[u] < 2:
            degree[u] += 1
            degree[v] += 1
            dfs(v, u + 1, common + have[v][u])
            degree[u] -= 1
            degree[v] -= 1


dfs(0, 1, 0)
print(M + N - 2 * best)
```

計算量：O(次数が全部 2 のグラフの個数 × N)

## 間違えやすいところ

- 1周の輪だけでなく、2つの輪に分かれたグラフ（3 頂点と 5 頂点など）もあります。

## 覚えておきたいこと

N がとても小さいときは、**目標の形を全部作って**、今とくらべる。
