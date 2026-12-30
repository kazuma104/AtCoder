# ABC262 Ex - Max Limited Sequence

[問題ページ](https://atcoder.jp/contests/abc262/tasks/abc262_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上限が同じ場所だけを集めて数える**

## 問題の要約

0〜M の整数からなる長さ N の数列で、Q 個の条件「L_j〜R_j の最大値が X_j」を全部満たすものは何通りですか（998244353 で割った余り）。

- N, Q ≤ 2×10^5

## 考え方

### それぞれの場所の上限

場所 i を含む条件の中で、X が一番小さいものが、その場所の上限になります。条件を X の小さい順に見て、まだ上限の決まっていない場所に X を書いていきます（書いた場所は **Union-Find** で飛ばす）。

どの条件にも入らない場所は、自由なので `M + 1` 通りです。

### 上限ごとに分ける

条件 (L, R, X) では、「L〜R の中に、X が1つ以上ある」必要があります。X になれるのは、**上限がちょうど X の場所**だけです（上限がもっと大きい場所は、この条件の中にはない）。だから、上限の値ごとに、別々に数えて掛ければよいです。

### 1つの X について

上限が X の場所を順に並べます。それぞれの場所は、「X にする（1通り）」か「X より小さくする（X 通り）」です。

`f[i]` = 最後に X にした場所が i 番目の数え方、とします。`S` = 今の場所まで進めたときの、全部の数え方の合計を持っておくと、

- 次の場所を X にする：f = S
- X にしない：S が X 倍になる

条件の右端に来たら、「最後の X が条件の左端より前」のものは失敗なので、S から引きます。左端は大きくなる一方で見ればよいので、1つの f を引くのは1回だけです。

## 小さい例で確認

入力
```text
3 3 2
1 2 2
2 3 3
```

出力
```text
5
```

1, 2 番目は上限 2、3番目は上限 3 で必ず 3 です。1, 2 番目に 2 が1つ以上あるのは 9 − 4 = 5 通りです。

## コード

```python
import sys
from bisect import bisect_left, bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[:3]
    MOD = 998244353
    queries = sorted(zip(data[5::3], data[3::3], data[4::3]))  # X の小さい順
    following = list(range(N + 2))  # まだ決まっていない次の場所

    def find(x):
        while following[x] != x:
            following[x] = following[following[x]]
            x = following[x]
        return x

    ans = 1
    free = N
    i = 0
    while i < Q:
        X = queries[i][0]
        group = []
        places = []  # 上限が X の場所
        while i < Q and queries[i][0] == X:
            _, l, r = queries[i]
            group.append((l, r))
            p = find(l)
            while p <= r:
                places.append(p)
                following[p] = p + 1
                p = find(p)
            i += 1
        places.sort()
        k = len(places)
        free -= k
        need = [0] * (k + 1)  # need[b] = b 番目まで進んだとき、最後の X は need[b] 番目以降
        for l, r in group:
            a = bisect_left(places, l) + 1
            b = bisect_right(places, r)
            if a > b:  # X になれる場所がない
                print(0)
                return
            if need[b] < a:
                need[b] = a
        # weight[j] = f[j] ÷ X^j の形で持つと、あとで引きやすい
        inv = pow(X, MOD - 2, MOD)
        weight = [1] + [0] * k
        S = 1  # weight の合計（本当の合計は S × X^今の番号）
        power = 1
        head = 0  # ここより前は、もう引いた
        inv_power = 1
        for j in range(1, k + 1):
            inv_power = inv_power * inv % MOD
            # f[j] = S × X^(j-1)、weight[j] = f[j] ÷ X^j
            weight[j] = S * inv % MOD
            S += weight[j]
            while head < need[j]:
                S -= weight[head]
                head += 1
            S %= MOD
            power = power * X % MOD
        ans = ans * S % MOD * power % MOD
    print(ans * pow(M + 1, free, MOD) % MOD)


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 上限が X の場所が1つもない条件があれば、答えは 0 です。

## 覚えておきたいこと

「範囲の最大値が X」の条件は、**場所ごとの上限**を求めて、**上限の値ごとに**独立に数える。
