# ABC217 F - Make Pair

[問題ページ](https://atcoder.jp/contests/abc217/tasks/abc217_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左端の相手を決める区間DP**

## 問題の要約

2N 人が一列に並んでいます。隣り合う仲のよい2人を選んで列から抜くことを N 回繰り返します。操作の方法は何通りありますか（998244353 で割った余り）。

- N ≤ 200

## 考え方

`dp[l][r]` = l 番目から r−1 番目までの人を、全部抜く操作の数、とします。

一番左の人 l の**相手 k** を決めます。すると、

- l と k の間の人は、2人が抜ける前に全部抜けている → `dp[l+1][k]` 通り
- k より右の人は、関係なく抜ける → `dp[k+1][r]` 通り

この2つのグループの操作は、好きな順に混ぜられます。左のグループは、間の組と (l, k) の組を合わせて a 組（(l, k) は必ず最後）、右は b 組なので、混ぜ方は `C(a + b, a)` 通りです。

短い区間から順に計算します。

## 小さい例で確認

入力
```text
2 3
1 2
3 4
2 3
```

出力
```text
2
```

(1,2) と (3,4) を抜く順番で2通りです。1 と 4 は仲がよくないので、(2,3) からは抜けません。

## コード

```python
N, M = map(int, input().split())
SIZE = 2 * N
MOD = 998244353
friend = [[False] * SIZE for _ in range(SIZE)]
for _ in range(M):
    a, b = map(int, input().split())
    friend[a - 1][b - 1] = True

comb = [[1] * (N + 1) for _ in range(N + 1)]
for i in range(1, N + 1):
    for j in range(1, i):
        comb[i][j] = (comb[i - 1][j - 1] + comb[i - 1][j]) % MOD

dp = [[0] * (SIZE + 1) for _ in range(SIZE + 1)]
for i in range(SIZE + 1):
    dp[i][i] = 1  # 誰もいない
for length in range(2, SIZE + 1, 2):
    for l in range(SIZE - length + 1):
        r = l + length
        total = 0
        for k in range(l + 1, r, 2):  # l の相手
            if friend[l][k]:
                pairs = (k - l + 1) // 2
                ways = dp[l + 1][k] * dp[k + 1][r] % MOD
                total += ways * comb[length // 2][pairs]
        dp[l][r] = total % MOD
print(dp[0][SIZE])
```

計算量：O(N³)

## 間違えやすいところ

- 2つのグループの操作を混ぜる順番を、掛け忘れないようにします。

## 覚えておきたいこと

両側が関係なく動くなら、**区間 DP で分けて、混ぜ方の C を掛ける**。
