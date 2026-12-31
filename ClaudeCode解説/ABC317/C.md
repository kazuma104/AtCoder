# ABC317 C - Remembering the Days

[問題ページ](https://atcoder.jp/contests/abc317/tasks/abc317_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：道を全部試す**

## 問題の要約

N 個の街と M 本の道路（長さ C_i）があります。同じ街を2度通らずに移動するときの、道路の長さの合計の最大値を求めてください。

- N ≤ 10

## 考え方

N が小さいので、**深さ優先探索**で全部の道を試します。

今いる街と、訪れた街の印、今までの長さを持って進みます。どの街で終わってもよいので、進むたびに最大値を更新します。

もどるときは、印を消します。道の数は、多くても `10! × e` = 約1000万より少ないです。

さらに速くするために、「訪れた街の集合と、今いる街」が同じなら結果も同じことを使って、結果を覚えておきます（メモ化）。状態は `2^10 × 10` 個だけです。

## 小さい例で確認

入力
```text
4 4
1 2 1
2 3 10
1 3 100
1 4 1000
```

出力
```text
1110
```

4 → 1 → 3 → 2 です。

## コード

```python
from functools import lru_cache

N, M = map(int, input().split())
road = [{} for _ in range(N)]
for _ in range(M):
    a, b, c = map(int, input().split())
    road[a - 1][b - 1] = c
    road[b - 1][a - 1] = c


@lru_cache(maxsize=None)
def longest(v, visited):  # 街 v から、まだ訪れていない街だけを通る最長
    best = 0
    for u, c in road[v].items():
        if not visited >> u & 1:
            best = max(best, c + longest(u, visited | 1 << u))
    return best


print(max(longest(v, 1 << v) for v in range(N)))
```

計算量：O(2^N × N²)

## 間違えやすいところ

- 始まりの街も、訪れた街に入れます。

## 覚えておきたいこと

N が10くらいなら、**道を全部試す**。集合をビットで持てばメモ化もできる。
