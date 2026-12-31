# ABC423 F - Loud Cicada

[問題ページ](https://atcoder.jp/contests/abc423/tasks/abc423_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「ちょうど M 種類」の包除原理**

## 問題の要約

種類 i のセミは、A_i の倍数の年に大量発生します。1〜Y 年のうち、ちょうど M 種類が大量発生する年は何回ありますか。

- N ≤ 20、Y, A_i ≤ 10^18

## 考え方

種類の集合 S を選ぶと、「S の全部が発生する年」は、A の**最小公倍数**の倍数なので、`Y ÷ lcm(S)` 回です（ほかの種類が発生してもよい）。

これを使って、「ちょうど M 種類」を求めます（**包除原理**）。ちょうど t 種類が発生する年は、大きさ k の集合の中で `C(t, k)` 回数えられます。そこで、大きさ k の集合に `(−1)^{k−M} C(k, M)` を掛けて足すと、t = M の年だけが1回残り、ほかは全部打ち消されます。

集合は `2^20` = 約100万個あります。最小公倍数が Y をこえたら、回数は 0 で、もっと種類を増やしても 0 なので、そこで捨てます。

## 小さい例で確認

入力
```text
3 2 100
2 3 5
```

出力
```text
23
```

2と3の倍数 16、2と5 が 10、3と5 が 6 の合計 32 から、3つ全部の 3 を3回引きます。

## コード

```python
from math import comb, gcd

N, M, Y = map(int, input().split())
A = list(map(int, input().split()))
# layers[k] = 大きさ k の集合の、最小公倍数の一覧（Y をこえたものは捨てる）
layers = [[1]] + [[] for _ in range(N)]
for a in A:
    for k in range(N - 1, -1, -1):
        new = layers[k + 1]
        for x in layers[k]:
            y = x // gcd(x, a) * a
            if y <= Y:
                new.append(y)
ans = 0
for k in range(M, N + 1):
    ans += (-1) ** (k - M) * comb(k, M) * sum([Y // x for x in layers[k]])
print(ans)
```

計算量：O(2^N log(値の最大))

## 間違えやすいところ

- 「M 種類以上」と「ちょうど M 種類」は違います。

## 覚えておきたいこと

「ちょうど M 個」は、**`(−1)^{k−M} C(k, M)` を掛ける包除原理**。
