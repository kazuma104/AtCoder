# ABC229 E - Graph Destruction

[問題ページ](https://atcoder.jp/contests/abc229/tasks/abc229_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：消すのを逆から見る**

## 問題の要約

グラフの頂点を 1, 2, …, N の順に消していきます。頂点 i まで消したときの連結成分の個数を、全部の i について答えてください。

- N, M ≤ 2×10^5

## 考え方

消していくのは大変なので、**逆から**見ます。何もない所に、頂点を N, N−1, …, 1 の順に**加えて**いきます。

頂点 i を加えると、

- 成分が1つ増える
- i より大きい番号の隣の頂点と、辺でつながる。違う成分同士がつながるたびに、1つ減る

これは **Union-Find** で簡単に計算できます。

## 小さい例で確認

入力
```text
3 2
1 2
2 3
```

出力
```text
1
1
0
```

1を消すと 2-3 が1つ、2も消すと 3 だけです。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)  # 番号の大きい隣だけ

parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


ans = [0] * (N + 1)
count = 0
for i in range(N, 0, -1):
    ans[i] = count  # i まで消したとき（i+1 〜 N だけがある）
    count += 1
    for to in graph[i]:
        a, b = find(i), find(to)
        if a != b:
            parent[a] = b
            count -= 1
print("\n".join(map(str, ans[1:])))
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 答えを記録するのは、頂点 i を加える**前**です。

## 覚えておきたいこと

「消していく」問題は、**逆から見て「加えていく」**。
