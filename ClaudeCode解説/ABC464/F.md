# ABC464 F - Random Vault Heist

[問題ページ](https://atcoder.jp/contests/abc464/tasks/abc464_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：途中の集まりごとに、次に増える額の平均を足す**

## 問題の要約

N 個の金庫に A_i 円があります。まだ開けていない金庫をランダムに1つずつ開け、盗んだ合計が X 円以上になったらやめます。盗んだ合計の平均を、998244353 で割った余りの形で求めてください。

- N ≤ 40、A_i ≤ 10^16

## 考え方

### 式にする

開けた金庫の集まりが S（k 個）で、合計が X より小さいとき、もう1つ開けます。

- k 個開けたときの集まりが S になる確率は `1 ÷ C(N, k)`（X で止まらずに開け続けたとしても、同じ。途中の合計は S の合計以下なので、止まっていない）
- 次に増える額の平均は `（全部の合計 − S の合計） ÷ (N − k)`

だから、答えは、合計が X より小さい全部の S について、この2つの積を足したものです。必要なのは、個数 k ごとの、

- 合計が X より小さい集まりの個数
- それらの合計の和

です。

### 半分ずつに分ける

2^40 通りは多いので、金庫を **20 個ずつ**に分け、それぞれ 2^20 通りの（個数、合計）を作ります（**半分全列挙**）。

左の集まりを合計の順に並べ、個数 i ごとに、「小さい方からの累積の個数・和」を作ります。右の集まりごとに、`X − （右の合計）` より小さい左の集まりが何番目までかを二分探索で求め、累積から取り出します。numpy でまとめて計算します。

## 小さい例で確認

入力
```text
3 4
1 2 5
```

出力
```text
499122183
```

開け方は 6 通りで、盗んだ合計は 8, 6, 8, 7, 5, 5 なので、平均は 13/2 です。

## コード

```python
import numpy as np

MOD = 998244353
N, X = map(int, input().split())
A = list(map(int, input().split()))


def subsets(B):  # 全部の選び方の（合計、個数）
    s = np.zeros(1, dtype=np.int64)
    k = np.zeros(1, dtype=np.int64)
    for b in B:
        s = np.concatenate((s, s + b))
        k = np.concatenate((k, k + 1))
    return s, k


h = N // 2
s1, k1 = subsets(A[:h])
s2, k2 = subsets(A[h:])
order = np.argsort(s1)
s1, k1 = s1[order], k1[order]
order = np.argsort(k2, kind="stable")  # 右は個数の順に並べておく
s2, k2 = s2[order], k2[order]
start = np.searchsorted(k2, np.arange(N - h + 1))
place = np.searchsorted(s1, X - s2, "left")  # 合計が X より小さくなる左の個数
r1, r2 = s1 % MOD, s2 % MOD
count = [0] * (N + 1)
total = [0] * (N + 1)
for i in range(h + 1):
    mask = k1 == i
    c = np.concatenate(([0], np.cumsum(mask)))[place]
    t = np.concatenate(([0], np.cumsum(r1 * mask)))[place] % MOD
    t = (t + c * r2) % MOD
    c = np.add.reduceat(c, start).tolist()
    t = np.add.reduceat(t, start).tolist()
    for j in range(N - h + 1):
        count[i + j] += c[j]
        total[i + j] += t[j]
everything = sum(A)
ans = 0
comb = 1  # C(N, k)
for k in range(N):
    x = everything * count[k] - total[k]
    ans += x * pow(comb * (N - k), -1, MOD)
    comb = comb * (N - k) // (k + 1)
print(ans % MOD)
```

計算量：O(2^{N/2} × N)

## 間違えやすいところ

- 合計がちょうど X なら、もう開けません。

## 覚えておきたいこと

ランダムな順の「止まるまでの合計」は、**止まっていない途中の集まりごとに、次の増え方の平均**を足す。40 個は半分全列挙。
