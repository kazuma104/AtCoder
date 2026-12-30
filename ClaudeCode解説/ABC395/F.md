# ABC395 F - Smooth Occlusion

[問題ページ](https://atcoder.jp/contests/abc395/tasks/abc395_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：削った後の上の歯の、上限をなだらかにする**

## 問題の要約

上の歯 U_i と下の歯 D_i が N 本ずつあります。1円で、1本の歯を 1 短くできます。「全部の i で U_i + D_i が同じ値 H」「隣の U の差が X 以下」にするための、最小の金額を求めてください。

- N ≤ 2×10^5

## 考え方

H が決まれば、金額は `Σ(U_i + D_i) − N × H` です。だから、できるだけ**大きい H** を求めればよいです。

### 上の歯の上限

削った後の上の歯は `U_i` 以下で、隣との差が X 以下です。だから、`U_j + |i − j| × X` より大きくもなれません。全部の j での最小を `u_i` とします。左から右、右から左の2回、

```
u[i] = min(u[i], u[i−1] + X),   u[i] = min(u[i], u[i+1] + X)
```

とすれば求まります。

### H の上限

上の歯を一番長い `u_i` にすると、差の条件は必ず満たされます。下の歯は `H − u_i` で、これが D_i 以下でなければならないので、`H ≤ u_i + D_i` です。

だから、`H = min(u_i + D_i)` が限界です。

H がこの値のとき、`u_i > H` となる所があると、下の歯がマイナスになってしまいますが、そこは上の歯を H まで短くすればよく、差の条件もくずれません。

## 小さい例で確認

入力
```text
4 3
3 1
4 1
5 9
2 6
```

出力
```text
15
```

H = 4 で、合計 31 − 16 = 15 です。

## コード

```python
import sys
input = sys.stdin.readline

N, X = map(int, input().split())
U, D = [], []
for _ in range(N):
    u, d = map(int, input().split())
    U.append(u)
    D.append(d)
total = sum(U) + sum(D)
for i in range(1, N):
    U[i] = min(U[i], U[i - 1] + X)
for i in range(N - 2, -1, -1):
    U[i] = min(U[i], U[i + 1] + X)
H = min(u + d for u, d in zip(U, D))
print(total - N * H)
```

計算量：O(N)

## 間違えやすいところ

- H は `min(U_i + D_i)` とは限りません。差の条件で、もっと小さくなることがあります。

## 覚えておきたいこと

「隣との差が X 以下」の上限は、**左から、右から、の2回**でなだらかにする。
