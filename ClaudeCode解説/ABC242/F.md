# ABC242 F - Black and White Rooks

[問題ページ](https://atcoder.jp/contests/abc242/tasks/abc242_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：黒が使う行と列の数を決める**

## 問題の要約

N×M のマスに、黒い飛車 B 個と白い飛車 W 個を置きます。黒と白がお互いに攻撃しない置き方は何通りですか（998244353 で割った余り）。

- N, M ≤ 50

## 考え方

### 条件の言いかえ

同じ行に黒と白があると、その間のどこかで隣り合う黒と白がいて、攻撃し合います。だから、**どの行にも、どの列にも、黒と白が一緒にいない**ことが条件です。

### 黒が使う行と列

黒がちょうど i 行 j 列を使うとします。白は、残りの `(N−i) × (M−j)` マスのどこにでも置けるので、

```
Σ C(N,i) × C(M,j) × f(i,j) × C((N−i)(M−j), W)
```

`f(i, j)` は「i 行 j 列の中に黒 B 個を置き、**どの行と列も使う**」置き方の数です。

### f を求める

i×j マスに自由に置く `C(ij, B)` 通りから、「実際には a 行 b 列しか使っていない」ものを引きます。

```
f(i, j) = C(ij, B) − Σ_{(a,b) ≠ (i,j)} C(i,a) × C(j,b) × f(a,b)
```

合計で約160万回の計算です。

## 小さい例で確認

入力
```text
2 2 1 1
```

出力
```text
4
```

ななめの位置に置くしかなく、黒の場所が4通りです。

## コード

```python
from math import comb


def main():
    N, M, B, W = map(int, input().split())
    MOD = 998244353
    C = [[comb(n, k) % MOD for k in range(51)] for n in range(51)]
    black = [comb(n, B) % MOD for n in range(N * M + 1)]
    white = [comb(n, W) % MOD for n in range(N * M + 1)]
    f = [[0] * (M + 1) for _ in range(N + 1)]
    ans = 0
    for i in range(1, N + 1):
        for j in range(1, M + 1):
            total = black[i * j]
            cj = C[j]
            for a in range(1, i + 1):
                s = 0
                fa = f[a]  # f[i][j] はまだ 0 なので、足しても問題ない
                for b in range(1, j + 1):
                    s += cj[b] * fa[b]
                total -= C[i][a] * (s % MOD)
            f[i][j] = total % MOD
            ways = C[N][i] * C[M][j] % MOD * f[i][j] % MOD
            ans += ways * white[(N - i) * (M - j)]
    print(ans % MOD)


main()
```

計算量：O(N²M²)

## 間違えやすいところ

- 「i 行 j 列以内」で数えると、同じ置き方を何度も数えてしまいます。

## 覚えておきたいこと

「ちょうど i 行 j 列を使う」は、**全体から、少ない場合を引く**。
