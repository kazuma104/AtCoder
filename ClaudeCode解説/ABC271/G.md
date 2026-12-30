# ABC271 G - Access Counter

[問題ページ](https://atcoder.jp/contests/abc271/tasks/abc271_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後にアクセスがあった時刻を状態にする**

## 問題の要約

毎日 0〜23 時ちょうどに、決まった人（T か A）が、T なら X%、A なら Y% の確率でアクセスします。N 回目のアクセスが A である確率を求めてください（mod 998244353）。

- N ≤ 10^18

## 考え方

時刻は24種類しかありません。「最後のアクセスがあった時刻」を状態にします。

### 次のアクセスの時刻

最後のアクセスが i 時のとき、次が j 時になる確率 `P[i][j]` は、

- 間の時刻は、全部アクセスがない
- j 時にアクセスがある

の積です。1周しても誰もアクセスしなかったら（確率 z）、同じことの繰り返しなので、`1 + z + z² + … = 1 ÷ (1 − z)` を掛けます。

### N 回目

最初は「0時の直前」なので、23時にアクセスがあったのと同じ状態です。P を N 回掛けた行列の、23行目を見ます。A の時刻の確率を全部足したものが答えです。

行列の N 乗は、2乗を繰り返して約60回で計算できます。

## 小さい例で確認

入力
```text
1 50 50
ATATATATATATATATATATATAT
```

出力
```text
665496236
```

2/3 です。

## コード

```python
N, X, Y = input().split()
N, X, Y = int(N), int(X), int(Y)
C = input()
MOD = 998244353
inv100 = pow(100, MOD - 2, MOD)
p = [(X if c == "T" else Y) * inv100 % MOD for c in C]
z = 1  # 1 日に 1 回もアクセスがない確率
for x in p:
    z = z * (1 - x) % MOD
loop = pow(1 - z, MOD - 2, MOD)
P = [[0] * 24 for _ in range(24)]
for i in range(24):
    none = loop
    for k in range(1, 25):
        j = (i + k) % 24
        P[i][j] = none * p[j] % MOD
        none = none * (1 - p[j]) % MOD

now = [0] * 24
now[23] = 1
while N > 0:
    if N & 1:
        now = [sum(now[i] * P[i][j] for i in range(24)) % MOD for j in range(24)]
    columns = list(zip(*P))
    P = [[sum(a * b for a, b in zip(row, col)) % MOD for col in columns] for row in P]
    N >>= 1
print(sum(now[j] for j in range(24) if C[j] == "A") % MOD)
```

計算量：O(24³ log N)

## 間違えやすいところ

- 次のアクセスが、ちょうど24時間後の同じ時刻になることもあります。

## 覚えておきたいこと

「N 回目」が大きいときは、**1回分の移り方を行列**にして累乗する。
