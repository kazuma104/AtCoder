# ABC149 E - Handshake

[問題ページ](https://atcoder.jp/contests/abc149/tasks/abc149_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上から M 番目を二分探索**

## 問題の要約

N 人のゲストから、左手と右手で握る相手を選びます（同じ人でもよい）。1回の幸福度は2人のパワーの和です。同じ組は1回だけで、M 回の握手の合計の最大値を求めてください。

- N ≤ 10^5、M ≤ N²

## 考え方

N² 個の和のうち、大きい方から M 個を足せばよいのですが、全部は作れません。

### 境目の値を探す

「和が T 以上の組は何個あるか」は、パワーを並べ替えておけば、左手の人ごとに**二分探索**で数えられます。

「T 以上の組が M 個以上ある」一番大きい T を、さらに二分探索で見つけます。

### 合計を求める

- 和が **T より大きい**組は、全部使う（M 個より少ない）。合計は累積和で求める
- 残りの回数は、全部 T の和の組を使う

numpy の `searchsorted` を使うと、全員分の二分探索をまとめて行えます。

## 小さい例で確認

入力
```text
3 4
1 2 3
```

出力
```text
20
```

大きい順に 6, 5, 5, 4 で 20 です。

## コード

```python
import numpy as np

N, M = map(int, input().split())
A = np.sort(np.array(input().split(), dtype=np.int64))
total = np.concatenate([[0], np.cumsum(A)])  # 累積和


def first(T):
    # 左手の人ごとに、和が T 以上になる最初の右手の位置
    return np.searchsorted(A, T - A)


ok, ng = 0, 2 * 10**5 + 1
while ng - ok > 1:
    T = (ok + ng) // 2
    if int((N - first(T)).sum()) >= M:
        ok = T
    else:
        ng = T

T = ok
position = first(T + 1)  # 和が T より大きい組
count = N - position
used = int(count.sum())
ans = int((A * count).sum() + (total[N] - total[position]).sum())
print(ans + (M - used) * T)
```

計算量：O(N log N × log(最大値))

## 間違えやすいところ

- T 以上の組を全部足すと、M 個より多くなることがあります。T ちょうどの組は別に数えます。

## 覚えておきたいこと

「大きい方から M 個」は、**M 番目の値を二分探索**で探す。
