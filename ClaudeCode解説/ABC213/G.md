# ABC213 G - Connectivity 2

[問題ページ](https://atcoder.jp/contests/abc213/tasks/abc213_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つながっている集合を数える**

## 問題の要約

グラフから辺をいくつか取り除きます。頂点 1 と k がつながっているものは何通りですか（k = 2〜N、998244353 で割った余り）。

- N ≤ 17

## 考え方

### 部品を2つ用意する

頂点の集合 S について、

- `all[S]` = S の中の辺を自由に残す・消す方法の数 = `2^(S の中の辺の数)`
- `connected[S]` = その中で、S が**全部つながっている**ものの数

### connected の計算

全体から、「つながっていないもの」を引きます。S の中の番号が一番小さい頂点を含む連結成分を T とすると、T と残りの間には辺がなく、残りは自由なので、

```
connected[S] = all[S] − Σ connected[T] × all[S から T を除いた集合]
```

T は「一番小さい頂点を含む、S より小さい集合」を全部試します。全体で約 `3^17 ÷ 2` = 6500万回です。

### 答え

頂点 1 の連結成分が S のとき、残りは自由です。だから、k を含む全部の S について `connected[S] × all[残り]` を足します。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 2
1 2
2 3
```

出力
```text
2
1
```

2 とつながるのは辺1が残る2通り、3 とつながるのは両方残る1通りです。

## コード

```python
def main():
    N, M = map(int, input().split())
    MOD = 998244353
    near = [0] * N
    for _ in range(M):
        a, b = map(int, input().split())
        near[a - 1] |= 1 << (b - 1)
        near[b - 1] |= 1 << (a - 1)

    FULL = 1 << N
    all_ = [1] * FULL
    connected = [0] * FULL
    for s in range(1, FULL):
        low = s & -s
        rest = s ^ low
        edges = bin(near[low.bit_length() - 1] & rest).count("1")
        all_[s] = all_[rest] * pow(2, edges, MOD) % MOD
        total = 0
        out = rest  # 連結成分に入らない頂点の集合（空でない）
        while out:
            total += connected[s ^ out] * all_[out] % MOD
            out = (out - 1) & rest
        connected[s] = (all_[s] - total) % MOD

    ans = [0] * N
    for s in range(1, FULL, 2):  # 頂点 1 を含む集合
        ways = connected[s] * all_[FULL - 1 - s] % MOD
        for k in range(1, N):
            if s >> k & 1:
                ans[k] += ways
    for k in range(1, N):
        print(ans[k] % MOD)


main()
```

計算量：O(3^N)

## 間違えやすいところ

- 一番小さい頂点を含む T だけを試さないと、同じものを何度も引いてしまいます。

## 覚えておきたいこと

「つながっている」の数え上げは、**全体 − つながっていない**（1つの頂点の成分で分ける）。
