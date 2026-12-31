# ABC244 G - Construct Good Path

[問題ページ](https://atcoder.jp/contests/abc244/tasks/abc244_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：木を回りながら偶奇を直す**

## 問題の要約

つながったグラフと 0/1 の文字列 S があります。頂点 i が出てくる回数の偶奇が s_i と同じになる道で、長さ 4N 以下のものを1つ作ってください。

- N ≤ 10^5

## 考え方

グラフから**木**を取り出し（深さ優先探索）、頂点 1 から木をぐるっと1周します。1周の長さは `2N − 1` です。

### 偶奇を直す

子 c の部分木を回り終わって、親 p にもどってきたとき、c の偶奇が間違っていたら、**もう一度 c へ行ってもどる**（`c, p` を加える）と直ります。その後 c へは行かないので、c は正しいまま決まります。

p の回数も1つ増えますが、p は後で直せます。

### 最後に頂点 1

最後に頂点 1 だけが間違っていることがあります。このとき、1つの子 c を使って、`c, 1, c` を加えます。c は2回増えるので変わらず、1 は1回増えて直ります。

長さは `(2N−1) + 2(N−1) + 3 = 4N` 以下です。

## 小さい例で確認

入力
```text
3 2
1 2
2 3
110
```

出力
```text
10
1 2 3 2 3 2 1 2 1 2
```

頂点1が3回、2が5回、3が2回出てきます（答えは一例）。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
S = [0] + list(map(int, input().strip()))

path = [1]
S[1] ^= 1  # S[v] = 1 なら、まだ偶奇が間違っている
seen = [False] * (N + 1)
seen[1] = True
parent = [0] * (N + 1)
v = 1
while True:
    while graph[v] and seen[graph[v][-1]]:
        graph[v].pop()
    if graph[v]:  # 子へ進む
        to = graph[v].pop()
        seen[to] = True
        parent[to] = v
        path.append(to)
        S[to] ^= 1
        v = to
    elif v == 1:
        break
    else:  # 親へもどる
        p = parent[v]
        path.append(p)
        S[p] ^= 1
        if S[v]:  # v を直すために、もう一度往復する
            path += [v, p]
            S[v] ^= 1
            S[p] ^= 1
        v = p
if S[1]:
    c = path[-2] if len(path) > 1 else 0
    path += [c, 1, c]
print(len(path))
print(*path)
```

計算量：O(N + M)

## 間違えやすいところ

- 再帰の関数で書くと、深い木で止まることがあります。スタックの代わりに親を覚えて進みます。

## 覚えておきたいこと

木は**葉の方から順に決める**と、直した所を後で壊さない。
