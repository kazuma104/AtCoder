# ABC245 D - Polynomial division

[問題ページ](https://atcoder.jp/contests/abc245/tasks/abc245_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番上の次数から順に割る**

## 問題の要約

多項式 A(x) と、C(x) = A(x) × B(x) の係数が与えられます。B(x) の係数を求めてください。

- 次数 < 100

## 考え方

筆算の割り算と同じように、**一番上の次数**から求めます。

C の一番上の係数は、A の一番上 × B の一番上 です。だから、

```
B_M = C_{N+M} ÷ A_N
```

B_M が分かったら、C から `B_M x^M × A(x)` を引きます。すると一番上の項が消え、次の B_{M−1} が同じように求まります。これを繰り返します。

## 小さい例で確認

入力
```text
1 1
1 1
2 3 1
```

出力
```text
2 1
```

(1 + x)(2 + x) = 2 + 3x + x² です。

## コード

```python
N, M = map(int, input().split())
A = list(map(int, input().split()))
C = list(map(int, input().split()))
B = [0] * (M + 1)
for i in range(M, -1, -1):
    B[i] = C[i + N] // A[N]
    for j in range(N + 1):
        C[i + j] -= B[i] * A[j]
print(*B)
```

計算量：O(NM)

## 間違えやすいところ

- 下の次数（A_0）から割ろうとすると、A_0 が 0 のときに困ります。A_N は 0 でないことが約束されています。

## 覚えておきたいこと

多項式の割り算は、**上の次数から順に**決める。
