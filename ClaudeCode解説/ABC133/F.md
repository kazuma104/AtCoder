# ABC133 F - Colorful Tree

[問題ページ](https://atcoder.jp/contests/abc133/tasks/abc133_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：根からの距離に分けて、まとめて答える**

## 問題の要約

辺に色と長さのある木があります。「色 x の辺の長さを全部 y に変えたときの、u と v の距離」を Q 回答えてください（変更はその質問だけ）。

- N, Q ≤ 10^5

## 考え方

### 距離を根からの値に分ける

u と v の一番近い共通の祖先（LCA）を w とすると、

```
距離(u, v) = D(u) + D(v) − 2 × D(w)
```

D は根からの距離です。色 x の長さを y に変えた場合の D(p) は、次の値で計算できます。

```
D(p) = 元の距離 − (根から p までの色 x の長さの合計) + y × (色 x の本数)
```

### 質問を先に全部読む

質問ごとに、u, v, w の3つの頂点に「色 x、長さ y、係数（+1, +1, −2）」を書き込んでおきます。

木を1回だけ深さ優先でたどり、**今の頂点までの、色ごとの本数と長さの合計**を配列で持ちます。頂点に着いたら、書き込まれた質問に答えを足します。戻るときに、配列も元に戻します。

### LCA の求め方

`up[k][v]` = 「v から 2^k 個上の祖先」を用意しておく方法（ダブリング）を使います。深さをそろえてから、同時に上っていきます。

## 小さい例で確認

入力
```text
3 1
1 2 1 10
2 3 2 20
1 5 1 3
```

出力
```text
25
```

色1の辺が 10 から 5 になり、5 + 20 = 25 です。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b, c, d = map(int, input().split())
    graph[a].append((b, c, d))
    graph[b].append((a, c, d))

# 親と深さを求める
parent = [0] * (N + 1)
depth = [0] * (N + 1)
stack = [1]
while stack:
    v = stack.pop()
    for u, c, d in graph[v]:
        if u != parent[v]:
            parent[u] = v
            depth[u] = depth[v] + 1
            stack.append(u)

up = [parent]  # up[k][v] = v から 2^k 個上の祖先
for _ in range(16):
    p = up[-1]
    up.append([p[x] for x in p])


def lca(u, v):
    if depth[u] < depth[v]:
        u, v = v, u
    diff = depth[u] - depth[v]
    k = 0
    while diff:
        if diff & 1:
            u = up[k][u]
        diff >>= 1
        k += 1
    if u == v:
        return u
    for p in reversed(up):
        if p[u] != p[v]:
            u, v = p[u], p[v]
    return parent[u]


asks = [[] for _ in range(N + 1)]  # 頂点ごとの質問
for i in range(Q):
    x, y, u, v = map(int, input().split())
    asks[u].append((i, x, y, 1))
    asks[v].append((i, x, y, 1))
    asks[lca(u, v)].append((i, x, y, -2))

ans = [0] * Q
count = [0] * N  # 今の頂点までの、色ごとの本数
length = [0] * N  # 今の頂点までの、色ごとの長さの合計
dist = 0
stack = [(1, 0, 0, True)]  # (頂点, 辺の色, 辺の長さ, 入るときか)
while stack:
    v, c, d, entering = stack.pop()
    if not entering:  # 戻るときは、元に戻す
        dist -= d
        count[c] -= 1
        length[c] -= d
        continue
    dist += d
    count[c] += 1
    length[c] += d
    stack.append((v, c, d, False))
    for i, x, y, sign in asks[v]:
        ans[i] += sign * (dist - length[x] + y * count[x])
    for u, color, w in graph[v]:
        if u != parent[v]:
            stack.append((u, color, w, True))
print("\n".join(map(str, ans)))
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 頂点ごとに全部の色の情報を保存すると、N² の大きさになってしまいます。

## 覚えておきたいこと

質問を先に全部読んで、**1回の探索でまとめて答える**（オフライン処理）。
