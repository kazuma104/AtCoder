# ABC311 F - Yet Another Grid Task

[問題ページ](https://atcoder.jp/contests/abc311/tasks/abc311_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：列ごとの高さに直す**

## 問題の要約

白と黒の N×M のマスがあります。「黒いマスの下と右下も黒」という条件を満たすように、白を黒に塗ります。できる盤は何通りですか（998244353 で割った余り）。

- N, M ≤ 2000

## 考え方

黒の下は必ず黒なので、列ごとに、黒は**下からいくつか続いた形**になります。だから、列 j の黒の高さを `h_j`（0〜N）とすれば、盤が決まります。

条件は、

- もともと黒いマスがあるので、`h_j ≥ low_j`（列 j の一番上の黒の高さ）
- 右下も黒なので、`h_{j+1} ≥ h_j − 1`

の2つです。

### DP

`dp[h]` = 今の列の高さが h になる方法の数、とします。次の列の高さが h' のとき、直前の列は `h' + 1` 以下なら何でもよいので、

```
新しい dp[h'] = dp[0] + dp[1] + … + dp[h' + 1]   （h' ≥ low のとき）
```

累積和で計算できます。

## 小さい例で確認

入力
```text
2 3
.#.
...
```

出力
```text
6
```

2列目の高さは 2、3列目の高さは 1 か 2、1列目の高さは 0〜2 のどれでもよいので、2 × 3 = 6 通りです。

## コード

```python
import numpy as np

N, M = map(int, input().split())
S = [input() for _ in range(N)]
MOD = 998244353
low = [0] * M
for j in range(M):
    for i in range(N):
        if S[i][j] == "#":
            low[j] = N - i
            break
dp = np.ones(N + 1, dtype=np.int64)
dp[:low[0]] = 0
for j in range(1, M):
    total = np.cumsum(dp) % MOD
    new = np.append(total[1:], total[-1])  # h' + 1 以下の合計
    new[:low[j]] = 0
    dp = new
print(int(dp.sum() % MOD))
```

計算量：O(NM)

## 間違えやすいところ

- 高さが N のときは、h' + 1 が範囲をこえるので、全部の合計にします。

## 覚えておきたいこと

「下も必ず黒」のような条件は、**列の高さ**だけで表せる。
