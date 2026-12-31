# ABC332 E - Lucky bag

[問題ページ](https://atcoder.jp/contests/abc332/tasks/abc332_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：袋を1つずつ、部分集合で埋める**

## 問題の要約

N 個のグッズ（重さ W_i）を D 個の袋に分けます（空の袋があってもよい）。重さの合計の分散の最小値を求めてください。

- D ≤ N ≤ 15

## 考え方

### 2乗の合計を最小にする

平均は、分け方によらず `（全部の合計） ÷ D` で決まっています。分散は `（x² の平均） − （平均）²` なので、**x² の合計**を最小にすればよいです。これなら整数だけで計算できます。

### 部分集合の DP

`dp[S]` = 集合 S のグッズを、今までの袋に入れたときの、x² の合計の最小、とします。袋を1つ増やすとき、最後の袋に入れる集合 T（S の部分集合）を全部試します。

```
新しい dp[S] = min_T ( dp[S − T] + （T の重さ）² )
```

袋には区別がないので、「T は S の中の一番番号の大きいグッズを含む」（か、空）と決めておくと、調べる量が減ります。

全体で約 `D × 3^15 ÷ 3` = 7000万回です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 3
3 5 3 6 3
```

出力
```text
0.888888888888889
```

(6), (5, 3), (3, 3) に分けて、6, 8, 6 です。

## コード

```python
def main():
    N, D = map(int, input().split())
    W = list(map(int, input().split()))
    full = 1 << N
    square = [0] * full  # 重さの合計の 2 乗
    for S in range(1, full):
        s = 0
        for i in range(N):
            if S >> i & 1:
                s += W[i]
        square[S] = s * s
    dp = square[:]
    for _ in range(D - 1):
        new = dp[:]  # 空の袋
        for S in range(1, full):
            top = 1 << (S.bit_length() - 1)
            rest = S ^ top
            best = dp[S]
            U = rest  # 最後の袋に入れないもの
            while U:
                x = dp[U] + square[S ^ U]
                if x < best:
                    best = x
                U = (U - 1) & rest
            new[S] = best
        dp = new
    total = sum(W)
    # Σx²/D - (Σx/D)² = (D Σx² - (Σx)²) / D²
    print((D * dp[full - 1] - total * total) / (D * D))


main()
```

計算量：O(D × 3^N)

## 間違えやすいところ

- 小数の平均を使って計算すると、大きい重さで誤差が出やすくなります。整数で計算し、最後に割ります。

## 覚えておきたいこと

分散の最小化は、平均が決まっているなら **2乗の合計の最小化**。
