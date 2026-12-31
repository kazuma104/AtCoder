# ABC271 E - Subsequence Path

[問題ページ](https://atcoder.jp/contests/abc271/tasks/abc271_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：道を順に見て、使うか使わないか**

## 問題の要約

N 個の都市と M 本の一方通行の道があります。道の番号の列 E が与えられ、「通った道の番号の列が E の部分列（順番を変えずに一部を取り出したもの）」になるように、都市 1 から N へ行く最短の距離を求めてください（行けなければ −1）。

- N, M, K ≤ 2×10^5

## 考え方

E を前から順に見て、それぞれの道を「使う」か「使わない」かを決めます。

`dist[v]` = 今までに見た道だけで、都市 v に着ける最短の距離、とします。

次の道が A → B（長さ C）なら、変わるのは都市 B だけです。

```
dist[B] = min(dist[B], dist[A] + C)
```

これを K 回行えば終わりです。順番が決まっているので、ダイクストラ法は必要ありません。

## 小さい例で確認

入力
```text
3 3 3
1 2 2
2 3 2
1 3 5
2 1 2
```

出力
```text
4
```

2番目と3番目の道（1→2、2→3）を使います。

## コード

```python
import sys
input = sys.stdin.readline

N, M, K = map(int, input().split())
roads = [tuple(map(int, input().split())) for _ in range(M)]
INF = 10**18
dist = [INF] * (N + 1)
dist[1] = 0
for e in map(int, input().split()):
    a, b, c = roads[e - 1]
    dist[b] = min(dist[b], dist[a] + c)
print(dist[N] if dist[N] < INF else -1)
```

計算量：O(N + M + K)

## 間違えやすいところ

- まだ行けない都市からの道は、INF より大きいままになるので、最後の判定は「INF より小さいか」とします。

## 覚えておきたいこと

使う順番が決まっているなら、**前から順に「使う・使わない」の DP**。
