# ABC275 E - Sugoroku 4

[問題ページ](https://atcoder.jp/contests/abc275/tasks/abc275_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ゴールした後は動かない**

## 問題の要約

マス 0 からマス N を目指すすごろくです。1〜M が同じ確率で出るルーレットを回し、N を超えた分だけもどります。K 回以内にゴールできる確率を求めてください（mod 998244353）。

- N ≤ 1000、M ≤ 10、K ≤ 1000

## 考え方

`dp[x]` = 今、マス x にいる確率、とします。1回回すごとに、

- ゴール（N）にいるなら、そのまま動かない
- そうでなければ、1〜M のそれぞれについて `dp[x] ÷ M` ずつ、次のマスに足す
- `x + 目` が N を超えたら、`N − (x + 目 − N) = 2N − (x + 目)` に移る

K 回繰り返した後の `dp[N]` が答えです。

計算は `K × N × M` = 1000万回です。`÷ M` は、mod の逆元を掛けます。

## 小さい例で確認

入力
```text
2 2 1
```

出力
```text
499122177
```

1回で 2 が出る確率は 1/2 です。

## コード

```python
def main():
    N, M, K = map(int, input().split())
    MOD = 998244353
    inv = pow(M, MOD - 2, MOD)
    dp = [0] * (N + 1)
    dp[0] = 1
    for _ in range(K):
        new = [0] * (N + 1)
        new[N] = dp[N]
        for x in range(N):
            if dp[x] == 0:
                continue
            p = dp[x] * inv % MOD
            for y in range(x + 1, x + M + 1):
                if y > N:
                    y = 2 * N - y
                new[y] += p
        dp = [v % MOD for v in new]
    print(dp[N])


main()
```

計算量：O(KNM)

## 間違えやすいところ

- ゴールした後は、もう回しません。N にいる確率はそのまま残します。

## 覚えておきたいこと

「K 回以内」の確率は、**ゴールしたら動かない**ようにして K 回進める。
