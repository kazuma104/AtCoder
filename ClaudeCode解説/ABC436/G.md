# ABC436 G - Linear Inequation

[問題ページ](https://atcoder.jp/contests/abc436/tasks/abc436_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：下の桁から、繰り上がりだけを覚える**

## 問題の要約

`A_1 x_1 + … + A_N x_N ≤ M` を満たす 0 以上の整数の組 (x_1, …, x_N) の個数を、998244353 で割った余りで求めてください。

- N, A_i ≤ 100、M ≤ 10^18

## 考え方

### ちょうどにする

「以下」は、係数 1 の余りの変数を1つ加えて、「`A_1 x_1 + … + A_N x_N + 1 × x_{N+1} = M`」とすれば、ちょうどになります。

### x を2進数の桁に分ける

M は大きいので、x の2進数の桁を、下から1桁ずつ決めます。下から k 桁目では、それぞれの x_i の桁が 0 か 1 です。1 にした変数の A の合計を s とすると、足し算の筆算と同じように、

```
（下からの繰り上がり c） + s
```

の一番下の桁が、M の k 桁目と同じでなければなりません。残りを 2 で割ったものが、次への繰り上がりです。

繰り上がりは ΣA ≤ 10001 以下なので、状態は約1万個です。

### たたみ込み

「合計が s になる選び方の数」の列は、`(1 + x^{A_1})(1 + x^{A_2})…` の係数です。1桁進めるのは、繰り上がりの列とこの列の**たたみ込み**をして、桁の合う添え字だけを1つおきに取り出すだけです。

M は 60 桁以下なので、たたみ込みは 60 回です。最後に、繰り上がりが 0 のものが答えです。

## 小さい例で確認

入力
```text
2 4
1 2
```

出力
```text
9
```

x_2 = 0 のとき 5 通り、1 のとき 3 通り、2 のとき 1 通りです。

## コード

```python
import numpy as np

MOD = 998244353
N, M = map(int, input().split())
A = list(map(int, input().split())) + [1]
total = sum(A)
ways = np.zeros(total + 1, dtype=np.int64)
ways[0] = 1
for a in A:
    ways[a:] = (ways[a:] + ways[:-a]) % MOD
size = 1 << (2 * total).bit_length()
rfft, irfft = np.fft.rfft, np.fft.irfft
w1, w2 = rfft(ways >> 15, size), rfft(ways & 32767, size)
dp = np.zeros(total + 1, dtype=np.int64)  # 繰り上がりごとの個数
dp[0] = 1
while M > 0:
    f1, f2 = rfft(dp >> 15, size), rfft(dp & 32767, size)
    high = np.rint(irfft(f1 * w1, size)).astype(np.int64) % MOD
    mid = np.rint(irfft(f1 * w2 + f2 * w1, size)).astype(np.int64) % MOD
    low = np.rint(irfft(f2 * w2, size)).astype(np.int64) % MOD
    new = ((high * (1 << 15) + mid) % MOD * (1 << 15) + low) % MOD
    part = new[M & 1:2 * total + 1:2]
    dp = np.zeros(total + 1, dtype=np.int64)
    dp[:len(part)] = part[:total + 1]
    M >>= 1
print(int(dp[0]))
```

計算量：O(log M × S log S)（S = ΣA）

## 間違えやすいところ

- `ways` は、同じ変数を2回使わない形（桁は 0 か 1）で作ります。

## 覚えておきたいこと

とても大きい M のちょうどの問題は、**2進数の下の桁から、繰り上がりを状態にした DP**。
