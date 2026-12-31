# ABC419 E - Subarray Sum Divisibility

[問題ページ](https://atcoder.jp/contests/abc419/tasks/abc419_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最初の L 個の値を決めれば、残りは決まる**

## 問題の要約

数列 A の数を 1 ずつ増やして、長さ L の連続する部分の合計が、全部 M の倍数になるようにします。最小の操作回数を求めてください。

- N, M ≤ 500、0 ≤ A_i < M

## 考え方

隣同士の部分 `[i, i+L)` と `[i+1, i+L+1)` の合計が、どちらも M の倍数なら、差の `A_{i+L} − A_i` も M の倍数です。だから、**L 個離れた数は、M で割った余りが同じ**でなければなりません。

つまり、`i, i + L, i + 2L, …` の数を1つのグループにして、余り x をグループごとに決めます。あとは、最初の L 個の余りの合計が M の倍数ならよいです。

### 計算

- `cost[i][x]` = グループ i の数を、全部、余り x にする回数。`（x − A_j） を M で割った余り` の合計
- `dp[s]` = 今までのグループの余りの合計が s のときの、最小の回数

グループは L 個、x が M 通り、s が M 通りなので、`500³` = 1億2500万回です。numpy で s についてまとめて計算します。

## 小さい例で確認

入力
```text
4 5 2
4 0 2 1
```

出力
```text
3
```

(4, 1, 4, 1) にします。1 + 2 = 3 回です。

## コード

```python
import numpy as np

N, M, L = map(int, input().split())
A = list(map(int, input().split()))
x = np.arange(M)
INF = 1 << 40
dp = np.full(M, INF, dtype=np.int64)
dp[0] = 0
# shift[a][s] = (s - a) mod M
shift = (x - x[:, None]) % M
for i in range(L):
    cost = np.zeros(M, dtype=np.int64)
    for a in A[i::L]:
        cost += (x - a) % M
    dp = (dp[shift] + cost[:, None]).min(axis=0)
print(dp[0])
```

計算量：O(L M²)

## 間違えやすいところ

- 1つの数だけを直すと、それを含む全部の部分の合計が変わります。

## 覚えておきたいこと

「長さ L の合計が全部 〜」は、**L 個離れた数が同じ**、という条件に直す。
