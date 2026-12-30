# ABC207 F - Tree Patrolling

[問題ページ](https://atcoder.jp/contests/abc207/tasks/abc207_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：警備の状態を3つに分ける**

## 問題の要約

木の頂点をいくつか選んで人を置きます。人は、自分と隣の頂点を警備します。警備される頂点がちょうど K 個になる置き方は何通りですか（K = 0〜N、mod 10^9+7）。

- N ≤ 2000

## 考え方

葉から順にまとめる**木DP**です。頂点 v の部分木について、v の状態を3つに分けます。

- 状態0：人がいない、まだ警備されていない
- 状態1：人がいない、子から警備されている
- 状態2：人がいる

`f[状態][警備された頂点の数]` = 置き方の数

### 子とまとめる

- v が 0、子が 2 → v は警備されて、状態1になり、個数が **+1**
- v が 2、子が 0 → 子が警備されて、個数が **+1**
- それ以外は、個数をそのまま足す（v が 0 で子が 0 か 1 → 0 のまま、など）

個数の部分は、多項式の掛け算と同じです。部分木の大きさまでしか計算しなければ、全体で O(N²) になります。

計算が多いので、**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
2
1 2
```

出力
```text
1
0
3
```

誰も置かなければ0個。それ以外の3通りは、2個とも警備されます。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
MOD = 10**9 + 7
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)


def multiply(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                result[i + j] = (result[i + j] + x * y) % MOD
    return result


def add(a, b):
    if len(a) < len(b):
        a, b = b, a
    a = a[:]
    for i, y in enumerate(b):
        a[i] += y
    return a


parent = [0] * (N + 1)
order = [1]
for v in order:
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            order.append(to)

f = [([1, 0], [0, 0], [0, 1]) for _ in range(N + 1)]
for c in reversed(order[1:]):
    v = parent[c]
    v0, v1, v2 = f[v]
    c0, c1, c2 = f[c]
    no_guard = add(c0, c1)
    # 最後に [0] + を付けると、個数が 1 増える
    new0 = multiply(v0, no_guard)
    new1 = add([0] + multiply(v0, c2)[:-1], multiply(v1, add(no_guard, c2)))
    new2 = multiply(v2, add([0] + c0[:-1], add(c1, c2)))
    f[v] = (new0, new1, new2)
    f[c] = None

for a, b, c in zip(*f[1]):
    print((a + b + c) % MOD)
```

計算量：O(N²)

## 間違えやすいところ

- 同じ頂点を、複数の人の分として何度も数えないようにします（だから状態を分ける）。

## 覚えておきたいこと

隣に影響する条件は、**頂点の状態を細かく分ける**木DP。
