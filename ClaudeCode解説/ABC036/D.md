# ABC036 D - 塗り絵

[問題ページ](https://atcoder.jp/contests/abc036/tasks/abc036_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：木DP**

## 問題の要約

N 個の島が木の形につながっています。島を白か黒に塗るとき、橋の両端が**両方とも黒**になってはいけません。塗り方は何通りか、10^9+7 で割った余りを求めてください。

- N ≤ 10^5

## 考え方

### 根を決めて、下から計算する

島1を一番上（根）とします。各島 v について、v より下の部分の塗り方を、**v の色で分けて**数えます。

- `white[v]`：v を白にしたときの、v 以下の塗り方の数
- `black[v]`：v を黒にしたときの、v 以下の塗り方の数

### 子から計算する式

子同士は影響し合わないので、掛け算でまとめます。

- v が白 → 子は白でも黒でもよい：`white[v] = Π (white[子] + black[子])`
- v が黒 → 子は白だけ：`black[v] = Π white[子]`

根まで計算したら、`white + black` が答えです。

再帰が深くなりすぎないように、上から順に並べたリストを作り、逆順に計算します。

## 小さい例で確認

入力
```text
3
1 2
2 3
```

出力
```text
5
```

一列に3つ並んでいます。全部で8通りのうち、黒が隣り合うのは 黒黒白、白黒黒、黒黒黒 の3通りなので、5通りです。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

# 根(1)から順に並べる
parent = [0] * (N + 1)
order = [1]
for v in order:
    for u in graph[v]:
        if u != parent[v]:
            parent[u] = v
            order.append(u)

MOD = 10**9 + 7
white = [1] * (N + 1)
black = [1] * (N + 1)
for v in reversed(order):  # 子から先に計算する
    p = parent[v]
    white[p] = white[p] * (white[v] + black[v]) % MOD
    black[p] = black[p] * white[v] % MOD

print((white[1] + black[1]) % MOD)
```

計算量：O(N)

## 間違えやすいところ

- 再帰で書くと、一列に長い木で再帰の上限を超えることがあります。
- 下に島がない島は、白も黒も1通りです。

## 覚えておきたいこと

木の数え上げは、**自分の状態ごとに分けて、子の結果を掛け合わせる**。
