# ABC152 F - Tree and Constraints

[問題ページ](https://atcoder.jp/contests/abc152/tasks/abc152_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：包除原理 + ビット**

## 問題の要約

木の辺を白か黒に塗ります。「u と v の間の道に、黒が1本以上ある」という条件が M 個あります。全部満たす塗り方は何通りですか。

- N ≤ 50、M ≤ 20

## 考え方

### 満たさない方を考える

「黒が1本以上」より、「**全部白**」の方が簡単に数えられます。そこで包除原理を使います。

M 個の条件から何個か選び、「選んだ条件は全部、満たさない」塗り方を数えます。選んだ道に含まれる辺は全部白に決まり、残りの辺は自由なので、`2^(自由な辺の数)` 通りです。

```
答え = Σ (−1)^(選んだ個数) × 2^(自由な辺の数)
```

選び方は `2^20` = 約100万通りです。

### 道をビットで表す

辺に番号を付け、道に含まれる辺を2進数で表します。根から頂点 v までの道を `path[v]` とすると、u と v の間の道は `path[u] XOR path[v]` です（共通の部分が消える）。

選んだ道をまとめるのは OR です。1つ少ない選び方の結果を再利用すれば、1回の OR で済みます。

## 小さい例で確認

入力
```text
3
1 2
2 3
1
1 3
```

出力
```text
3
```

全部で4通り。両方白の1通りを引いて3通りです。

## コード

```python
N = int(input())
graph = [[] for _ in range(N + 1)]
for i in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append((b, 1 << i))
    graph[b].append((a, 1 << i))

path = [0] * (N + 1)  # 根からの道の辺（ビット）
stack = [(1, 0)]
while stack:
    v, parent = stack.pop()
    for u, edge in graph[v]:
        if u != parent:
            path[u] = path[v] | edge
            stack.append((u, v))

# (選んだ道の辺, 符号) を、条件を1つずつ増やしながら作る
states = [(0, 1)]
for _ in range(int(input())):
    u, v = map(int, input().split())
    p = path[u] ^ path[v]
    states += [(edges | p, -sign) for edges, sign in states]

print(sum(sign << (N - 1 - bin(edges).count("1")) for edges, sign in states))
```

計算量：O(2^M)

## 間違えやすいところ

- 塗り方を全部試すと、2^49 通りになってしまいます。

## 覚えておきたいこと

「1つ以上ある」条件がいくつもあるときは、**「全部ない」で包除原理**。
