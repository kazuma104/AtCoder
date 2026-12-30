# ABC391 G - Many LCS

[問題ページ](https://atcoder.jp/contests/abc391/tasks/abc391_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：LCS の表の増え方を、ビットで状態にする**

## 問題の要約

長さ N の文字列 S と整数 M があります。長さ M の英小文字列 26^M 通りのうち、S との最長共通部分列（LCS）の長さが k であるものの個数を、`k = 0, …, N` について求めてください（998244353 で割った余り）。

- N ≤ 10、M ≤ 100

## 考え方

### LCS の表

文字列 T を1文字ずつのばしながら、普通の LCS の DP の1行

```
L[j] = （S の先頭 j 文字） と （今の T） の LCS の長さ
```

を考えます。次の行は、今の行と、加える文字だけで決まります。

`L[j]` は、j が1増えるごとに、0 か 1 だけ増えます。だから、1行は、「どこで増えるか」の **N ビット**で表せます。状態は `2^10 = 1024` 通りだけです。

### DP の中に DP

`dp[行の状態]` = その行になる T の個数、として、T に1文字ずつ加えていきます。状態と文字から次の状態への表は、先に作っておきます。S に出てこない文字は、行を変えません。

最後に、立っているビットの個数（= LCS の長さ）ごとに合計します。

## 小さい例で確認

入力
```text
2 2
ab
```

出力
```text
576 99 1
```

どちらも含まないものは 24² = 576、ちょうど ab は 1 通りです。

## コード

```python
N, M = map(int, input().split())
S = input()
MOD = 998244353


def step(state, c):  # 行 state に、文字 c を加えた後の行
    old = [0]
    for j in range(N):
        old.append(old[-1] + (state >> j & 1))
    new = [0]
    for j in range(N):
        if S[j] == c:
            new.append(old[j] + 1)
        else:
            new.append(max(new[j], old[j + 1]))
    return sum((new[j + 1] - new[j]) << j for j in range(N))


letters = sorted(set(S))
table = [[step(s, c) for c in letters] for s in range(1 << N)]
dp = [0] * (1 << N)
dp[0] = 1
for _ in range(M):
    new = [x * (26 - len(letters)) for x in dp]  # S にない文字
    for s, x in enumerate(dp):
        if x:
            for t in table[s]:
                new[t] += x
    dp = [x % MOD for x in new]
ans = [0] * (N + 1)
for s, x in enumerate(dp):
    ans[bin(s).count("1")] += x
print(*[x % MOD for x in ans])
```

計算量：O(2^N × N × M)

## 間違えやすいところ

- 表の行の値をそのまま状態にすると多いので、「増えるかどうか」だけを持ちます。

## 覚えておきたいこと

DP の結果ごとに個数を数えたいときは、**DP の1行を、外側の DP の状態にする**。
