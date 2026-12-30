# ABC314 F - A Certain Game

[問題ページ](https://atcoder.jp/contests/abc314/tasks/abc314_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：チームの合体を木にして、上から足す**

## 問題の要約

N 人が1人ずつのチームから始め、N − 1 回の試合で、2チームが戦っては合体します。人数が a と b のチームが戦うと、a 人のチームが勝つ確率は `a ÷ (a + b)` です。それぞれの人の、勝った回数の期待値を求めてください（mod 998244353）。

- N ≤ 2×10^5

## 考え方

1回の試合で、a 人のチームの全員に `a ÷ (a+b)`、b 人のチームの全員に `b ÷ (a+b)` を足します。1人ずつ足すと、合わせて `N²` になってしまいます。

### 合体を木で表す

試合ごとに、新しい頂点を作り、戦った2つのチームをその子にします。すると、全体が1つの木になり、葉が人、中の頂点が「合体したチーム」です。

試合で足す確率は、**チームの頂点**に1回だけ書いておきます。その人が勝つ回数の期待値は、その葉から根までの頂点に書かれた値の合計です。

根から順に、親の合計を子に足していけば、全体で O(N) で全員分が求まります。

今のチームの頂点は、UnionFind で見つけます。

## 小さい例で確認

入力
```text
5
1 2
4 3
5 3
1 4
```

出力
```text
698771048 698771048 964969543 964969543 133099248
```

人1は、1回目に 1/2、4回目に 2/5 で、合計 9/10 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    MOD = 998244353
    inv = [0, 1] + [0] * N
    for i in range(2, N + 1):
        inv[i] = MOD - MOD // i * inv[MOD % i] % MOD
    parent = list(range(2 * N))  # 木での親（根は自分）
    top = list(range(2 * N))  # UnionFind
    size = [1] * (2 * N)
    value = [0] * (2 * N)

    def find(v):
        while top[v] != v:
            top[v] = top[top[v]]
            v = top[v]
        return v

    for i in range(N - 1):
        p, q = find(data[1 + 2 * i] - 1), find(data[2 + 2 * i] - 1)
        new = N + i
        a, b = size[p], size[q]
        value[p] = a * inv[a + b] % MOD
        value[q] = b * inv[a + b] % MOD
        size[new] = a + b
        parent[p] = parent[q] = top[p] = top[q] = new
    for v in range(2 * N - 3, -1, -1):  # 番号の大きい頂点ほど上にある
        value[v] = (value[v] + value[parent[v]]) % MOD
    print(*value[:N])


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 一番上の頂点（最後のチーム）には、値を足しません。

## 覚えておきたいこと

グループの合体と「全員に足す」は、**合体の木**を作って、最後に上から伝える。
