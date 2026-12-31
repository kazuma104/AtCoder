# ABC232 F - Simple Operations on Sequence

[問題ページ](https://atcoder.jp/contests/abc232/tasks/abc232_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替えの順番をビットDPで**

## 問題の要約

数列 A に、「1つの数を 1 増減する（X 円）」「隣の2つを入れ替える（Y 円）」を行い、B と同じにします。最小の費用を求めてください。

- N ≤ 18

## 考え方

最後に、A のどの数がどの場所に行くかを決めれば、費用が決まります。

- 増減の費用：`|A_i − B_j| × X`
- 入れ替えの費用：必要な回数は、**順番が逆になっている組の数**（転倒数）× Y

順番は 18! 通りあるので、**ビット DP** を使います。

`dp[S]` = 「集合 S の数を、前から順に並べた」ときの最小の費用、とします。次の場所 `j = S の個数` に、まだ使っていない数 i を置くとき、

- 増減：`|A_i − B_j| × X`
- 入れ替え：i を置くとき、「i より前にあって、**まだ置いていない数**」を追い越すので、その個数 × Y

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 3 1
1 5
4 1
```

出力
```text
4
```

入れ替えて (5, 1)、5 を 4 にして 1+3 = 4 円です。

## コード

```python
def main():
    N, X, Y = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    INF = 10**30
    dp = [INF] * (1 << N)
    dp[0] = 0
    for s in range((1 << N) - 1):
        now = dp[s]
        b = B[bin(s).count("1")]  # 次の場所に来るべき数
        skipped = 0  # i より前にあって、まだ置いていない数
        for i in range(N):
            if not s >> i & 1:
                cost = now + abs(A[i] - b) * X + skipped * Y
                if cost < dp[s | 1 << i]:
                    dp[s | 1 << i] = cost
                skipped += 1
    print(dp[-1])


main()
```

計算量：O(2^N × N)

## 間違えやすいところ

- 増減と入れ替えの順番は、費用に関係ありません。別々に足して大丈夫です。

## 覚えておきたいこと

隣同士の入れ替えの最小回数は**転倒数**。ビット DP では「まだ置いていない前の数」を数える。
