# ABC299 F - Square Subsequence

[問題ページ](https://atcoder.jp/contests/abc299/tasks/abc299_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1回目の終わりの場所を決める**

## 問題の要約

文字列 S があります。空でない文字列 T で、T を2回つなげた TT が、S の部分列（順番を変えずに一部を取り出したもの）になるものは何種類ありますか（998244353 で割った余り）。

- |S| ≤ 100

## 考え方

同じ T を2回数えないように、T の取り出し方を1つに決めます。**一番左から順に、見つけたらすぐ使う**（貪欲）ことにすると、T ごとに取り出し方が1つに決まります。

### 1回目の終わりを決める

1回目の T が、場所 k で終わると決めます。すると、2回目の T は、k の次から貪欲に取り出します。

`dp[i][j]` = 「1回目は場所 i まで、2回目は場所 j まで使った」途中の文字列の個数、とします。次の文字 c を決めると、

```
i → i より後で最初の c の場所
j → j より後で最初の c の場所
```

と、同時に進みます。i = k になったものを数えれば、1回目がちょうど k で終わる T の個数です。

k を全部試して足します。状態は `k × (N − k)` 個、文字は26種類なので、全体で約430万回です。

## 小さい例で確認

入力
```text
ababbaba
```

出力
```text
8
```

a, b, ab, ba, bb, abb, bab, aba の8種類です。

## コード

```python
def main():
    S = input()
    N = len(S)
    MOD = 998244353
    # after[i] = 場所 i 以後の (文字ごとの最初の場所の次)
    after = [{} for _ in range(N + 1)]
    for i in range(N - 1, -1, -1):
        after[i] = dict(after[i + 1])
        after[i][S[i]] = i + 1
    ans = 0
    for k in range(1, N):  # 1 回目は最初の k 文字の中で、ちょうど k 文字目で終わる
        dp = [[0] * (N + 1) for _ in range(k + 1)]
        dp[0][k] = 1
        for i in range(k):
            for j in range(k, N):
                x = dp[i][j]
                if x == 0:
                    continue
                for c, to in after[i].items():
                    if to <= k and c in after[j]:
                        t = after[j][c]
                        dp[to][t] = (dp[to][t] + x) % MOD
        ans += sum(dp[k])
    print(ans % MOD)


main()
```

計算量：O(26 N³)

## 間違えやすいところ

- 1回目が貪欲で場所 k に終わっても、2回目が最後まで取り出せなければ数えません。

## 覚えておきたいこと

部分列の種類は、**一番左から貪欲に取る**と、1つずつちょうど1回数えられる。
