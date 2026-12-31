# ABC199 E - Permutation

[問題ページ](https://atcoder.jp/contests/abc199/tasks/abc199_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前から使った数の集合**

## 問題の要約

1〜N の並べ替えのうち、「最初の X_i 個の中に、Y_i 以下の数が Z_i 個以下」という M 個の条件を全部満たすものは何通りありますか。

- N ≤ 18、M ≤ 100

## 考え方

条件は「最初の X 個に**何が入っているか**」だけで決まり、順番は関係ありません。

だから、使った数の集合を状態にします。

`dp[S]` = 最初の |S| 個に使った数の集合が S になる並べ方の数

S に最後に加えた数を i とすると、`dp[S]` は、`dp[S から i を除いた集合]` の合計です。

S の個数が X_i と同じ条件を調べ、1つでも破っていれば `dp[S] = 0` にします。

約470万回の計算なので、**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
3 1
2 2 1
```

出力
```text
4
```

最初の2個に 1 と 2 の両方が入る2通りを除いて、4通りです。

## コード

```python
N, M = map(int, input().split())
rules = [[] for _ in range(N + 1)]
for _ in range(M):
    x, y, z = map(int, input().split())
    rules[x].append(((1 << y) - 1, z))  # Y 以下の数の集合

dp = [0] * (1 << N)
dp[0] = 1
for s in range(1, 1 << N):
    for small, z in rules[bin(s).count("1")]:
        if bin(s & small).count("1") > z:
            break
    else:
        ways = 0
        rest = s
        while rest:
            low = rest & -rest
            ways += dp[s ^ low]
            rest ^= low
        dp[s] = ways
print(dp[-1])
```

計算量：O(2^N × (N + M))

## 間違えやすいところ

- 条件を調べるのは、個数がちょうど X のときだけです。

## 覚えておきたいこと

「最初の何個か」の条件は、**使ったものの集合**の DP。
