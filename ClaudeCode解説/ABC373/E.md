# ABC373 E - How to Win the Election

[問題ページ](https://atcoder.jp/contests/abc373/tasks/abc373_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：他の人が追いこすのに必要な票をくらべる**

## 問題の要約

N 人の候補者がいて、全部で K 票のうち、今 A_i 票ずつ入っています。自分より票が多い人が M 人より少なければ当選です。それぞれの候補者が当選を確定させるために必要な、最小の追加の票数を求めてください（できなければ −1）。

- N ≤ 2×10^5

## 考え方

残りの票を R とします。候補者 i に X 票入った後、残りの `R − X` 票を、ほかの人がどう使っても、i を追いこす人が M 人にならなければ確定です。

### 判定

i の票数は `A_i + X` です。追いこすには、`t = A_i + X + 1` 票が必要です。i を落とすのに一番安いのは、i 以外で**票の多い方から M 人**を選び、t に足りない分を足すことです。

```
必要な票 = Σ max(0, t − A_j)    （i 以外の上から M 人）
```

これが `R − X` より多ければ、確定です。A を小さい順に並べ、累積和を作っておけば、t より少ない人の範囲を二分探索で見つけて、すぐに計算できます。

- i が上から M 人に入っているときは、上から M + 1 人から i を除いたもの

### X を探す

X が大きいほど確定しやすいので、X を**二分探索**します。numpy で、全員をまとめて行います。

`M = N` のときは、追いこす人は N − 1 人以下なので、全員がいつも確定（0）です。

## 小さい例で確認

入力
```text
5 2 16
3 1 4 1 5
```

出力
```text
2 -1 1 -1 0
```

残りは2票です。5票の人を2人が追いこす（6票にする）には 2 + 3 = 5 票必要なので、もう確定しています。

## コード

```python
import numpy as np

N, M, K = map(int, input().split())
A = np.array(input().split(), dtype=np.int64)
R = K - int(A.sum())
if M == N:
    print(*[0] * N)
else:
    order = np.argsort(A, kind="stable")
    S = A[order]
    P = np.zeros(N + 1, dtype=np.int64)
    P[1:] = np.cumsum(S)
    place = np.empty(N, dtype=np.int64)
    place[order] = np.arange(N)
    inside = place >= N - M  # 上から M 人に入っている
    low = np.where(inside, N - M - 1, N - M)

    def sure(X):  # X 票入ったら確定するか（全員まとめて）
        t = A + X + 1
        p = np.searchsorted(S, t)  # t より少ない人の数
        n = np.maximum(p - low, 0)
        n -= inside & (n > 0)  # 自分を除く
        total = P[np.maximum(p, low)] - P[low]
        total -= np.where(inside & (p > low), A, 0)
        # n * t が大きくなりすぎないように、割り算でくらべる
        rest = R - X + total
        return (n > 0) & (rest // np.maximum(n, 1) < t)

    ng = np.full(N, -1, dtype=np.int64)
    ok = np.full(N, R + 1, dtype=np.int64)  # R + 1 はできない印
    while True:
        go = ok - ng > 1
        if not go.any():
            break
        mid = (ok + ng) // 2
        good = sure(mid)
        ok = np.where(go & good, mid, ok)
        ng = np.where(go & ~good, mid, ng)
    print(*np.where(ok > R, -1, ok).tolist())
```

計算量：O(N log N log K)

## 間違えやすいところ

- 自分より票の多い人が、もう M 人以上いれば、必要な票は 0 なので、確定しません。

## 覚えておきたいこと

「確定する」は、**相手が一番うまくやっても負けない**こと。相手の最小の費用を計算してくらべる。
