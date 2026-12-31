# ABC253 Ex - We Love Forest

[問題ページ](https://atcoder.jp/contests/abc253/tasks/abc253_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：集合ごとに木と森を数える**

## 問題の要約

N 頂点のグラフに、M 本の候補から1本ずつランダムに選んで（同じものを何度選んでもよい）辺を加えます。K 回後に輪がない（森である）確率を、K = 1〜N−1 について求めてください（mod 998244353）。

- N ≤ 14、M ≤ 500

## 考え方

輪がないためには、K 回とも違う候補を選ばなければなりません。K 本の森の作り方が F(K) 個あれば、選ぶ順番が K! 通りなので、確率は `F(K) × K! ÷ M^K` です。

### 木の数

`tree[S]` = 頂点の集合 S 全体をつなぐ木の数、とします。木から辺を1本取ると、2つの木に分かれます。S を T と残りに分ける全部の方法について、

```
tree[T] × tree[残り] × (T と残りを結ぶ辺の数)
```

を足すと、同じ木を「辺の数 = |S| − 1」回ずつ数えるので、最後に割ります。

### 森の数

`forest[S][e]` = S の中の、辺が e 本の森の数、とします。S の一番小さい頂点を含む木 T を決めると、

```
forest[S][e] += tree[T] × forest[残り][e − (|T| − 1)]
```

どちらも、S の部分集合を全部見るので `3^14` = 480万回くらいです。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 2
1 2
1 2
```

出力
```text
1
0
```

候補が両方とも 1-2 なので、2本選ぶと必ず輪になります。

## コード

```python
def main():
    N, M = map(int, input().split())
    MOD = 998244353
    masks = []
    for _ in range(M):
        u, v = map(int, input().split())
        masks.append(1 << (u - 1) | 1 << (v - 1))
    FULL = 1 << N
    inside = [0] * FULL  # 両端が S の中にある辺の数
    for m in masks:
        inside[m] += 1
    for i in range(N):
        for s in range(FULL):
            if s >> i & 1:
                inside[s] += inside[s ^ (1 << i)]

    size = [bin(s).count("1") for s in range(FULL)]
    inv = [0] + [pow(i, MOD - 2, MOD) for i in range(1, N + 1)]
    tree = [0] * FULL
    forest = [[0] * N for _ in range(FULL)]
    forest[0][0] = 1
    for s in range(1, FULL):
        low = s & -s
        rest = s ^ low
        if rest == 0:
            tree[s] = 1
        else:
            total = 0
            t = (rest - 1) & rest  # low 以外で T に入れるもの
            while True:
                a = low | t
                b = s ^ a
                if tree[a] and tree[b]:
                    total += tree[a] * tree[b] % MOD * (inside[s] - inside[a] - inside[b])
                if t == 0:
                    break
                t = (t - 1) & rest
            tree[s] = total % MOD * inv[size[s] - 1] % MOD
        now = forest[s]
        t = rest
        while True:
            a = low | t
            x = tree[a]
            if x:
                e = size[a] - 1
                other = forest[s ^ a]
                for k in range(size[s ^ a] + 1):
                    if k < N and other[k]:
                        now[k + e] = (now[k + e] + x * other[k]) % MOD
            if t == 0:
                break
            t = (t - 1) & rest

    p = 1
    inv_m = pow(M, MOD - 2, MOD)
    for k in range(1, N):
        p = p * k % MOD * inv_m % MOD
        print(forest[FULL - 1][k] * p % MOD)


main()
```

計算量：O(3^N × N)

## 間違えやすいところ

- 同じ2頂点を結ぶ候補が何本もあるとき、それぞれ別の辺として数えます。

## 覚えておきたいこと

森の数は、**一番小さい頂点を含む木を決めて**、残りに分ける集合の DP。
