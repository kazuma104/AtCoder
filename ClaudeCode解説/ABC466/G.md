# ABC466 G - Segment Sum Constraints

[問題ページ](https://atcoder.jp/contests/abc466/tasks/abc466_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：累積和の順番の式にして、多項式の和で数える**

## 問題の要約

N 個の正の整数 A について、「L_i 〜 R_i 番目の合計が S_i」という条件が M 個あります。全部を満たす A の個数を、998244353 で割った余りで求めてください（無限にあれば Infinity）。

- N ≤ 8、S_i ≤ 10^9

## 考え方

### 累積和にする

`P_0 = 0, P_i = A_1 + … + A_i` とします。A が正なので `P_0 < P_1 < … < P_N` です。条件は `P_R − P_{L−1} = S` です。

条件でつながった番号は、1つが決まれば全部決まるので、**グループ**にまとめます。

### 0 個か、無限か

「P_j − P_i は、少なくともいくつか」の最大を、全部の組について求めます（**ワーシャル–フロイド法**）。自分自身との差が正になれば、矛盾しているので 0 個です。

矛盾がなくて、ある境目 i と i + 1 を、どのグループもまたいでいないなら、その間をいくらでも広げられるので、無限です。

### 数える

それ以外なら、有限です。番号が1つだけのグループは、ほかのグループの点にはさまれています。はさむ2点の差が g で、間に m 個あるなら、置き方は `C(g − 1, m)` 通りです。

番号が2つ以上のグループは、全部で 4 個以下です。0 の入ったグループは固定なので、動かすのは **3 個以下**です。1つずつ場所を決めて、残りの個数を足していきます。

場所は 10^9 通りもありますが、残りの個数は、場所の**区切りごとに多項式**（次数 8 以下）になります。区切りになるのは、「ほかのグループの動ける範囲のはしが、入れかわる場所」です。区切りごとに、最初の 10 か所だけを計算し、残りの合計は、差分をくり返しとって

```
Σ_{i<n} f(i) = Σ_j （j 回差分をとった最初の値） × C(n, j + 1)
```

で求めます。

## 小さい例で確認

入力
```text
3 1
1 3 5
```

出力
```text
6
```

合計が 5 の 3 つの正の整数は C(4, 2) = 6 通りです。

## コード

```python
from math import comb


def main():
    MOD = 998244353
    N, M = map(int, input().split())
    INF = 1 << 60
    # D[i][j] = P_j - P_i の、分かっている最小
    D = [[-INF] * (N + 1) for _ in range(N + 1)]
    for i in range(N + 1):
        D[i][i] = 0
        if i < N:
            D[i][i + 1] = 1
    group = list(range(N + 1))
    for _ in range(M):
        l, r, s = map(int, input().split())
        D[l - 1][r] = max(D[l - 1][r], s)
        D[r][l - 1] = max(D[r][l - 1], -s)
        a, b = group[l - 1], group[r]
        group = [min(a, b) if g == a or g == b else g for g in group]
    for k in range(N + 1):
        for i in range(N + 1):
            for j in range(N + 1):
                D[i][j] = max(D[i][j], D[i][k] + D[k][j])
    if any(D[i][i] > 0 for i in range(N + 1)):
        print(0)
        return
    for i in range(N):
        if not any(group[a] == group[b] for a in range(i + 1) for b in range(i + 1, N + 1)):
            print("Infinity")
            return
    # グループの番号は、一番小さい番号。場所は、その点の P で表す
    heads = [g for g in range(N + 1) if group[g] == g and group.count(g) > 1]
    points = [i for i in range(N + 1) if group.count(group[i]) > 1]
    H = len(heads)

    def finish(place):  # 2 つ以上のグループの場所が、全部決まったとき
        result = 1
        for a, b in zip(points, points[1:]):
            g = place[group[b]] + D[group[b]][b] - place[group[a]] - D[group[a]][a]
            result *= comb(g - 1, b - a - 1)
        return result

    def critical(k, x):  # グループ k の場所の区切り（グループ x の場所からの差）
        e = heads[k]
        result = {D[x][e], -D[e][x]}
        for f in heads[k + 1:]:
            result |= {D[x][f] - D[e][f], D[f][e] - D[f][x]}
        return result

    def solve(k, place):
        if k == H:
            return finish(place)
        c = heads[k]
        low = max(t + D[x][c] for x, t in place.items())
        high = min(t - D[c][x] for x, t in place.items())
        cuts = {low, high + 1}
        for x, t in place.items():
            for w in critical(k, x):
                cuts |= {t + w, t + w + 1}
            for e in range(k + 1, H):  # 後のグループの区切りが入れかわる場所
                for v in critical(e, x):
                    for w in critical(e, c):
                        cuts |= {t + v - w, t + v - w + 1}
        cuts = sorted(x for x in cuts if low <= x <= high + 1)
        total = 0
        for l, r in zip(cuts, cuts[1:]):
            n = r - l
            values = [solve(k + 1, {**place, c: l + i}) for i in range(min(n, 10))]
            if n <= 10:
                total += sum(values)
                continue
            for j in range(10):
                total += values[0] * comb(n, j + 1)
                values = [b - a for a, b in zip(values, values[1:])]
        return total

    print(solve(1, {0: 0}) % MOD)


main()
```

計算量：O(区切りの個数と次数だけの計算。S の大きさによらない)

## 間違えやすいところ

- 条件が矛盾しているときは、無限ではなく 0 です。先に矛盾を調べます。

## 覚えておきたいこと

範囲が大きくても、個数が**区切りごとに多項式**なら、少しの点だけ計算して、差分で合計できる。
