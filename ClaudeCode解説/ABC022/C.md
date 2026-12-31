# ABC022 C - Blue Bird

[問題ページ](https://atcoder.jp/contests/abc022/tasks/abc022_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ワーシャル・フロイド法**

## 問題の要約

家 1 から出発し、同じ道を2回通らずに、ほかの家を1軒以上回って家 1 に戻ります。通る道の長さの合計の最小値を求めてください。不可能なら −1 です。

- N ≤ 300

## 考え方

### 旅を3つに分ける

旅の形は必ず次のようになります。

```
家1 → u → （家1を通らない道） → v → 家1      （u と v は違う家）
```

最初に使う道と最後に使う道は、家1につながる別々の道です。

### 真ん中の最短距離

家1を**取り除いた**グラフで、すべての2点間の最短距離を求めておきます。N = 300 なので、ワーシャル・フロイド法が使えます。

あとは u と v の全部の組で、次の合計の最小を取ります。

```
(1 から u) + (u から v の最短) + (v から 1)
```

真ん中では家1を通らないので、最初と最後の道を2回使う心配はありません。最短の道なら、同じ道を2回通ることもありません。

## 小さい例で確認

入力
```text
4 4
1 2 3
2 3 2
1 3 4
3 4 1
```

出力
```text
9
```

1 → 2 → 3 → 1 と回って、3 + 2 + 4 = 9 です。

## コード

```python
import sys
import numpy as np
input = sys.stdin.readline

N, M = map(int, input().split())
INF = 10**12
dist = np.full((N, N), INF, dtype=np.int64)  # 家1(添字0)は使わない
first = np.full(N, INF, dtype=np.int64)  # 家1からの直接の道
for i in range(N):
    dist[i, i] = 0
for _ in range(M):
    u, v, l = map(int, input().split())
    if u == 1:
        first[v - 1] = l
    else:
        dist[u - 1, v - 1] = dist[v - 1, u - 1] = l

for k in range(1, N):
    dist = np.minimum(dist, dist[:, k:k + 1] + dist[k:k + 1, :])

# total[u][v] = 1 → u → v → 1
total = dist + first[:, None] + first[None, :]
for i in range(N):
    total[i, i] = INF  # 同じ道の往復は禁止
ans = int(total.min())
print(ans if ans < INF else -1)
```

計算量：O(N³)

## 間違えやすいところ

- u = v を許すと、同じ道の往復になってしまいます。
- 家1を残したまま最短距離を求めると、真ん中で家1を通り、同じ道を2回使うことがあります。

## 覚えておきたいこと

「ある点を通る一番短い閉路」は、**その点を除いて**最短距離を求める。
