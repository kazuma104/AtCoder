# ABC227 F - Treasure Hunting

[問題ページ](https://atcoder.jp/contests/abc227/tasks/abc227_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きいK個の和を式にする**

## 問題の要約

マス目の左上から右下へ、右か下に進みます。通ったマスの数のうち、大きい方 K 個の合計が最小になるようにしてください。

- H, W ≤ 30

## 考え方

### 大きい K 個の和の、別の求め方

どんな数 x についても、

```
(大きい K 個の和) ≤ K × x + Σ max(a − x, 0)
```

が成り立ちます。そして、x が**ちょうど K 番目に大きい数**のとき、両方が等しくなります。

- 理由：a ≤ x + max(a−x, 0) なので、K 個足せば左は右以下になる

だから、「大きい K 個の和」は「右側を、x についても最小にしたもの」と同じです。

### 解き方

x を、マスに書かれた数の全部（最大900通り）について試します。x を決めれば、それぞれのマスのコストは `max(a − x, 0)` なので、普通の最短経路の DP で最小が求まります。それに `K × x` を足し、全部の中の最小が答えです。

900通り × 900マスなので、すぐに終わります。

## 小さい例で確認

入力
```text
2 2 1
1 5
3 2
```

出力
```text
3
```

1 → 3 → 2 の道で、最大は 3 です。

## コード

```python
def main():
    H, W, K = map(int, input().split())
    A = [list(map(int, input().split())) for _ in range(H)]
    best = 10**18
    for x in {a for row in A for a in row}:
        INF = 10**18
        dp = [INF] * W
        dp[0] = 0
        for row in A:
            left = INF
            for j in range(W):
                left = min(left, dp[j]) + max(row[j] - x, 0)
                dp[j] = left
        best = min(best, dp[-1] + K * x)
    print(best)


main()
```

計算量：O((HW)²)

## 間違えやすいところ

- 道ごとに K 番目の数は違いますが、全部の x を試して最小をとるので、気にしなくて大丈夫です。

## 覚えておきたいこと

「大きい K 個の和」の最小化は、**K×x + Σ max(a−x, 0)** にして x を全部試す。
