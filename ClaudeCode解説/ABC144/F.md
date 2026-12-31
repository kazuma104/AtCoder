# ABC144 F - Fork in the Road

[問題ページ](https://atcoder.jp/contests/abc144/tasks/abc144_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：期待値と、訪れる確率**

## 問題の要約

部屋 1〜N と一方通行の通路（番号の小さい方から大きい方へ）があります。各部屋で通路をランダムに選んで進みます。通路を1本だけ塞げるとき、部屋 N に着くまでに通る通路の数の期待値を、最小にしてください。

- N ≤ 600

## 考え方

### 塞がないときの期待値

`E[v]` = 「部屋 v から N まで通る通路の数の期待値」とします。N に近い方から、

```
E[v] = 1 + (行き先の E の平均)
```

### どれを塞ぐか

部屋 v の通路を1本塞ぐなら、**E が一番大きい行き先**への通路が最善です。だから、候補は部屋ごとに1つだけです。通路が1本しかない部屋では塞げません。

### 塞いだ効果

`P[v]` = 「部屋 v を訪れる確率」とします。部屋 v の E が `E'[v]` に変わると、その部屋を訪れたときだけ影響するので、全体の期待値の変化は、

```
P[v] × (E'[v] − E[v])
```

です。番号は大きくなるだけなので、同じ部屋を2回訪れることはなく、この計算で正しくなります。一番大きく減るものを選びます。

## 小さい例で確認

入力
```text
4 6
1 4
2 3
1 3
1 2
3 4
2 4
```

出力
```text
1.5
```

E[3] = 1、E[2] = 1.5、E[1] = 1 + (0+1+1.5)/3。部屋1で部屋2への通路を塞ぐと、1 + (0+1)/2 = 1.5 です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    s, t = map(int, input().split())
    graph[s].append(t)

E = [0.0] * (N + 1)
for v in range(N - 1, 0, -1):
    E[v] = 1 + sum(E[u] for u in graph[v]) / len(graph[v])

P = [0.0] * (N + 1)  # 訪れる確率
P[1] = 1.0
for v in range(1, N):
    for u in graph[v]:
        P[u] += P[v] / len(graph[v])

change = 0.0  # 期待値の変化（マイナスほどよい）
for v in range(1, N):
    if len(graph[v]) >= 2:
        costs = [E[u] for u in graph[v]]
        new = 1 + (sum(costs) - max(costs)) / (len(costs) - 1)
        change = min(change, P[v] * (new - E[v]))
print(E[1] + change)
```

計算量：O(N + M)

## 間違えやすいところ

- 塞ぐたびに全部計算し直すと、最悪で 600 × 18万 = 約1億回になります。

## 覚えておきたいこと

1か所の変化の影響は、「**そこを訪れる確率 × 変化の大きさ**」。
