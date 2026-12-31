# ABC310 G - Takahashi And Pass-The-Ball Game

[問題ページ](https://atcoder.jp/contests/abc310/tasks/abc310_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：移動の回数を2倍ずつ増やす**

## 問題の要約

N 人の高橋さんが、ボールを B_i 個ずつ持っています。1〜K からランダムに x を選び、「全員が同時に、A_i 番目の人へ全部渡す」ことを x 回行います。最後に持っている個数の期待値を、全員について求めてください（mod 998244353）。

- N ≤ 2×10^5、K ≤ 10^18

## 考え方

`V_m` = 「1回後、2回後、…、m 回後の個数の合計」（人ごとの列）とします。答えは `V_K ÷ K` です。

`P^m` を「m 回渡す」操作とすると、

- `V_{2m} = V_m + P^m V_m`（m+1〜2m 回後は、1〜m 回後のものをさらに m 回渡したもの）
- `V_{m+1} = P(V_m) + P(B)`（全部を1回渡し、最初の1回分を足す）

が成り立ちます。K の2進数を**上の桁から**見て、2倍と +1 を繰り返せば、約60回で V_K になります。

「m 回渡すと誰に着くか」も、一緒に持っておきます。2倍にするには、`to[to[i]]` とします。

渡す計算は、`numpy.bincount` で、行き先ごとに合計します。

## 小さい例で確認

入力
```text
3 2
3 1 1
1 0 8
```

出力
```text
499122181 0 499122181
```

1回後は (8, 0, 1)、2回後は (1, 0, 8) なので、平均は (4.5, 0, 4.5) です。

## コード

```python
import numpy as np

MOD = 998244353
N, K = map(int, input().split())
A = np.array(input().split(), dtype=np.int64) - 1
B = np.array(input().split(), dtype=np.int64)


def give(to, x):  # x[i] を to[i] に渡す（合計は 2^53 より小さいので正確）
    return np.rint(np.bincount(to, weights=x, minlength=N)).astype(np.int64) % MOD


first = give(A, B)
total = np.zeros(N, dtype=np.int64)
to = np.arange(N)  # m 回渡したときの行き先
for bit in bin(K)[2:]:
    total = (total + give(to, total)) % MOD
    to = to[to]
    if bit == "1":
        total = (give(A, total) + first) % MOD
        to = A[to]
print(*(total * pow(K % MOD, MOD - 2, MOD) % MOD).tolist())
```

計算量：O(N log K)

## 間違えやすいところ

- 選ぶ回数は 1〜K なので、0 回後（最初の状態）は合計に入れません。

## 覚えておきたいこと

とても多い回数の合計は、**「2倍」と「+1」の組み合わせ**で求める。
