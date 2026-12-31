# ABC230 G - GCD Permutation

[問題ページ](https://atcoder.jp/contests/abc230/tasks/abc230_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2重の包除原理**

## 問題の要約

順列 P について、`gcd(i, j) ≠ 1` かつ `gcd(P_i, P_j) ≠ 1` となる組 (i, j)（i ≤ j）は何個ですか。

- N ≤ 2×10^5

## 考え方

### メビウス関数

「最大公約数が 1 でない」ことは、**メビウス関数** μ を使って、公約数の足し引きで表せます。

```
(gcd(x, y) ≠ 1 なら 1、そうでなければ 0) = −Σ μ(d)   （d は x と y の公約数で、2 以上）
```

μ(d) は、d が違う素数 k 個の積なら `(−1)^k`、同じ素数で2回割れるなら 0 です。

### 2つの条件

i の側の約数を a、P の側の約数を b とすると、

```
答え = Σ_{a≥2} Σ_{b≥2} μ(a) μ(b) × (組の数)
```

組の数は、「i が a の倍数で、P_i が b の倍数」となる i の個数を c として、`c(c+1) ÷ 2` です（i = j もよい）。

### 計算量

a を決めて、a の倍数の i を全部見て、P_i の約数 b ごとに個数を数えます。a の倍数の個数の合計も、約数の個数の平均も小さいので、全体で約1000万回です。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
6
5 1 3 2 4 6
```

出力
```text
6
```

(3,3), (3,6), (4,4), (4,6), (5,5), (6,6) の6個です。

## コード

```python
def main():
    N = int(input())
    P = [0] + list(map(int, input().split()))
    # メビウス関数
    mu = [0, 1] + [0] * (N - 1)
    for i in range(1, N + 1):
        if mu[i]:
            for j in range(2 * i, N + 1, i):
                mu[j] -= mu[i]
    # μ が 0 でない、2 以上の約数
    divisors = [[] for _ in range(N + 1)]
    for d in range(2, N + 1):
        if mu[d]:
            for j in range(d, N + 1, d):
                divisors[j].append(d)

    count = [0] * (N + 1)
    ans = 0
    for a in range(2, N + 1):
        if mu[a] == 0:
            continue
        total = 0
        for i in range(a, N + 1, a):
            for b in divisors[P[i]]:
                count[b] += 1
                total += mu[b] * count[b]  # 1 + 2 + ... + c を順に足す
        for i in range(a, N + 1, a):
            for b in divisors[P[i]]:
                count[b] = 0
        ans += mu[a] * total
    print(ans)


main()
```

計算量：O(N log² N)

## 間違えやすいところ

- 条件が2つとも「1 でない」なので、a も b も 2 以上だけを足します（マイナスが2つで、符号は消える）。

## 覚えておきたいこと

「互いに素でない」は、**メビウス関数で公約数の足し引き**にする。
