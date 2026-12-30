# ABC463 F - Senshuraku

[問題ページ](https://atcoder.jp/contests/abc463/tasks/abc463_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後の最大は、今の最大 M か M + 1**

## 問題の要約

2N 人の選手が、(1, 2), (3, 4), … と1試合ずつします（勝つ確率は半々）。今までの勝ち数は A_i です。最後に勝ち数が最大の人の中から、同じ確率で優勝が選ばれます。それぞれの優勝する確率を、998244353 で割った余りの形で求めてください。

- N ≤ 2×10^5

## 考え方

今の最大を M とします。最後の最大は、`M + 1` か `M` のどちらかです。

### 場合 1：最大が M + 1

M の人が、少なくとも1人勝つ場合です。M + 1 になるのは、勝った M の人だけです。

- M 同士の試合（a 組）：必ずちょうど1人が M + 1 になる
- M とそれ以外の試合（b 組）：1/2 で M + 1 になる

だから、人数は `a + （b 回コインを投げて表の回数）` です。ある人が優勝する確率は、「自分が勝つ 1/2」×「（自分も入れた人数）の逆数の平均」です。

### 場合 2：最大が M

M の人が全員負ける場合です。M 同士の試合が1つでもあれば、起こりません（a = 0）。確率は `1 ÷ 2^b` です。このとき、最大の M になるのは、

- M の人（b 人、全員負けたまま）
- 相手が M だった、M − 1 の人（必ず勝っている。e 人）
- M − 1 同士の試合（c 組）：必ずちょうど1人
- M − 1 と、もっと少ない人の試合（d 組）：1/2 で1人

人数は `b + e + c + （d 回のコイン）` です。

### 逆数の平均

どちらも、「`k + （n 回のコインの表の回数）` の逆数の平均」が分かればよく、

```
Σ_i C(n, i) ÷ 2^n ÷ (k + i)
```

で計算できます。同じ種類の選手は同じ確率なので、必要な計算は 4 通りくらいです。

## 小さい例で確認

入力
```text
2
1 0
0 0
```

出力
```text
665496236 166374059 582309206 582309206
```

選手 1 が勝てば（1/2）、必ず優勝です。負ければ、1, 2 と、3 か 4 の 3 人が並びます。確率は 2/3, 1/6, 1/12, 1/12 です。

## コード

```python
MOD = 998244353
N = int(input())
A = []
for _ in range(N):
    A += list(map(int, input().split()))
S = 2 * N + 5
inverse = [0, 1] + [0] * S
for i in range(2, S + 2):
    inverse[i] = -(MOD // i) * inverse[MOD % i] % MOD
half = inverse[2]


def average(k, n):  # 1 / (k + (n 回のコインの表の回数)) の平均
    total = 0
    c = pow(half, n, MOD)  # C(n, i) / 2^n
    for i in range(n + 1):
        total += c * inverse[k + i] % MOD
        c = c * (n - i) % MOD * inverse[i + 1] % MOD
    return total % MOD


M = max(A)
a = b = c = d = e = 0
for i in range(0, 2 * N, 2):
    x, y = max(A[i], A[i + 1]), min(A[i], A[i + 1])
    if x == y == M:
        a += 1
    elif x == M:
        b += 1
        e += y == M - 1
    elif x == y == M - 1:
        c += 1
    elif x == M - 1:
        d += 1
# 場合 1
win_a = half * average(a, b) % MOD if a else 0  # M 同士
win_b = half * average(a + 1, b - 1) % MOD if b else 0  # M とそれ以外
# 場合 2
tie_all = tie_d = 0
if a == 0:
    p = pow(half, b, MOD)
    tie_all = p * average(b + e + c, d) % MOD
    if d:
        tie_d = p * half % MOD * average(b + e + c + 1, d - 1) % MOD
ans = []
for i in range(2 * N):
    x, y = A[i], A[i ^ 1]
    if x == M:
        ans.append(win_a if y == M else (win_b + tie_all) % MOD)
    elif x == M - 1:
        if y == M:
            ans.append(tie_all)
        elif y == M - 1:
            ans.append(tie_all * half % MOD)
        else:
            ans.append(tie_d)
    else:
        ans.append(0)
print(*ans)
```

計算量：O(N)

## 間違えやすいところ

- M − 1 の人の相手が M のとき、場合 2 では必ず勝っています。確率 1/2 をもう一度掛けてはいけません。

## 覚えておきたいこと

「最大の人の中から選ぶ」は、**最大の値で場合分け**し、人数の逆数の平均を求める。
