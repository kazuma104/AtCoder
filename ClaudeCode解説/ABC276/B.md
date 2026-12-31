# ABC276 B - Adjacency List

[問題ページ](https://atcoder.jp/contests/abc276/tasks/abc276_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つながりのリスト**

## 問題の要約

N 個の都市と M 本の道路があります。都市ごとに、直接つながっている都市の個数と、その番号を小さい順に出力してください。

- N, M ≤ 10^5

## 考え方

都市ごとにリストを作り、道路 (a, b) を読んだら、a のリストに b を、b のリストに a を入れます。最後に並べ替えて出力します。

## 小さい例で確認

入力
```text
4 3
1 2
1 3
2 3
```

出力
```text
2 2 3
2 1 3
2 1 2
0
```

都市 4 はどこともつながっていません。

## コード

```python
import sys

input = sys.stdin.readline
N, M = map(int, input().split())
g = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    g[a].append(b)
    g[b].append(a)
for i in range(1, N + 1):
    print(len(g[i]), *sorted(g[i]))
```

計算量：O(N + M log M)

## 間違えやすいところ

- `[[]] * (N + 1)` と書くと、全部が同じリストになってしまいます。

## 覚えておきたいこと

この持ち方を**隣接リスト**という。グラフの基本。
