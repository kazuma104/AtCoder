# ABC240 G - Teleporting Takahashi

[問題ページ](https://atcoder.jp/contests/abc240/tasks/abc240_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2次元は45度回して、3つ目は何回使うか**

## 問題の要約

3次元のマス (0,0,0) から、隣のマスへの移動をちょうど N 回行い、(X, Y, Z) に着く方法は何通りですか（998244353 で割った余り）。

- N ≤ 10^7

## 考え方

### 1次元のとき

n 回で +Z だけ進むには、+1 が `(n + Z) ÷ 2` 回必要なので、`C(n, (n+Z)/2)` 通りです（割り切れなければ 0）。

### 2次元のとき

45度回して `p = x + y`、`q = x − y` とすると、1回の移動で p も q も ±1 します。しかも、p と q の変わり方は自由に選べます。だから、1次元2つ分の掛け算になります。

```
C(n, (n+X+Y)/2) × C(n, (n+X−Y)/2)
```

### 3次元

z 方向の移動が N 回の中の k 回だとします。どの回かを選ぶのが C(N, k) 通りなので、

```
答え = Σ_k C(N, k) × (1次元で k 回) × (2次元で N−k 回)
```

N が1000万なので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 2 0 0
```

出力
```text
1
```

x 方向に2回進むだけです。

## コード

```python
from array import array


def main():
    N, X, Y, Z = map(int, input().split())
    MOD = 998244353
    X, Y, Z = abs(X), abs(Y), abs(Z)
    if X + Y + Z > N or (X + Y + Z - N) % 2:
        print(0)
        return
    fact = array("i", [1]) * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = array("i", [1]) * (N + 1)
    inv[N] = pow(fact[N], MOD - 2, MOD)
    for i in range(N, 0, -1):
        inv[i - 1] = inv[i] * i % MOD

    ans = 0
    # z 方向に k 回、残りの n = N - k 回は x と y
    for k in range(Z, N - X - Y + 1, 2):
        n = N - k
        up = (k + Z) // 2
        p = (n + X + Y) // 2
        q = (n + X - Y) // 2
        # C(N,k) × C(k,up) × C(n,p) × C(n,q) を、階乗でまとめて書く
        ways = inv[up] * inv[k - up] % MOD * fact[n] % MOD
        ways = ways * inv[p] % MOD * inv[n - p] % MOD
        ways = ways * inv[q] % MOD * inv[n - q] % MOD
        ans += ways
    print(ans % MOD * fact[N] % MOD)


main()
```

計算量：O(N)

## 間違えやすいところ

- 回数の偶奇が合わないと着けません。

## 覚えておきたいこと

上下左右の移動は**45度回して2つの1次元**に。3つ目の方向は、**使う回数で分けて**足す。
