# ABC288 Ex - A Nameless Counting Problem

[問題ページ](https://atcoder.jp/contests/abc288/tasks/abc288_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つ選んで、同じ数を何個か取り除く**

## 問題の要約

0 ≤ A_1 ≤ A_2 ≤ … ≤ A_N ≤ M で、全部の XOR が X になる数列の個数を求めてください（998244353 で割った余り）。

- N ≤ 200、M, X < 2^30

## 考え方

### 順番のある場合

まず、並べる順番も区別する t 個の列（0〜M、XOR が X）の個数 `s(t)` を求めます。

上のビットから見て、M のビットが 1 の所で、「0 を選んで M より小さくなった数」（自由な数）が初めて出てくる場所を決めます。それが下から b 番目のビットで、自由な数が i 個（1個以上）なら、

- 自由な数の下の b ビットは何でもよいので、**1個だけは XOR を合わせるために使う** → `(2^b)^(i−1)`
- 残りの t − i 個は、下の b ビットが M のもの以下 → `((M の下 b ビット) + 1)^(t−i)`
- ビット b の XOR：`t − i` の偶奇が X のビットと同じ

### 順番のない場合に直す

`w(k, t)` = 「小さい順に並べた k 個」と「順番のある t 個」の、全部の XOR が X になる個数、とします。`w(0, t) = s(t)` で、求めるのは `w(N, 0)` です。

小さい順の k 個から「数 v を j 個取り除く」方法（v が m 個あれば j = 1〜m）は、全部でちょうど **k 通り**です。だから、

```
k × w(k, t) = Σ_{j=1}^{k} （v を j 個取り除いたときの個数）
```

- j が奇数：v は XOR に1個分残る → 順番のある方に1個増えたのと同じ：`w(k − j, t + 1)`
- j が偶数：v は XOR で消える → v は何でもよい：`(M + 1) × w(k − j, t)`

これで、k を小さい方から順に計算できます。同じ偶奇の合計を持っておけば、全体で O(N²) です。

## 小さい例で確認

入力
```text
3 3 2
```

出力
```text
5
```

(0,0,2), (0,1,3), (1,1,2), (2,2,2), (2,3,3) です。

## コード

```python
from math import comb


def main():
    N, M, X = map(int, input().split())
    MOD = 998244353

    s = []
    for t in range(N + 1):
        total = 0
        for b in range(29, -1, -1):
            if M >> b & 1:
                free = 1 << b
                low = (M & (free - 1)) + 1
                power_free = [1] * (t + 1)
                power_low = [1] * (t + 1)
                for i in range(t):
                    power_free[i + 1] = power_free[i] * free % MOD
                    power_low[i + 1] = power_low[i] * low % MOD
                for i in range(1, t + 1):  # このビットで自由になる数が i 個
                    if (t - i) % 2 == X >> b & 1:
                        total += comb(t, i) % MOD * power_free[i - 1] % MOD * power_low[t - i]
                now = t % 2  # 誰も自由にならないときの XOR
            else:
                now = 0
            if now != X >> b & 1:
                break
        else:
            total += 1  # 全部 M のとき
        s.append(total % MOD)

    w = [s]
    # sums[p][t] = 偶奇が p の k についての w(k, t) の合計
    sums = [s[:] + [0], [0] * (N + 2)]
    for k in range(1, N + 1):
        inv = pow(k, MOD - 2, MOD)
        odd = sums[(k - 1) % 2]
        even = sums[k % 2]
        new = [(odd[t + 1] + (M + 1) * even[t]) * inv % MOD for t in range(N - k + 1)]
        for t, x in enumerate(new):
            even[t] = (even[t] + x) % MOD
        w.append(new)
    print(w[N][0])


main()
```

計算量：O(N² log M)

## 間違えやすいところ

- t = 0 のときは、XOR が 0 なので、X = 0 のときだけ 1 です。

## 覚えておきたいこと

「並べ替えを区別しない」数え方は、**1つ選んで取り除く**式で、区別する数え方に直せる。
