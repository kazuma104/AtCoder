# ABC381 F - 1122 Subsequence

[問題ページ](https://atcoder.jp/contests/abc381/tasks/abc381_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：使った値の集合ごとに、一番早い終わりを持つ**

## 問題の要約

数列 A（値は 20 以下）から、いくつか選んで（続いていなくてよい）、「1番目と2番目、3番目と4番目、…が同じで、どの値もちょうど2回」という列を作ります。一番長い長さを求めてください。

- N ≤ 2×10^5、A_i ≤ 20

## 考え方

値は 20 種類なので、「もう使った値の集合」を**ビット**で表します。

`dp[S]` = 集合 S の値を全部使った列を作るとき、**最後の場所の最小**（作れなければ無限大）

早く終わるほど、残りが長くて得なので、最小だけを持てばよいです。

次に値 c を使うときは、dp[S] より後ろで、c が2回出てくる一番早い場所に進みます。これを、

`next[c][i]` = i 番目より後ろで、c が2回目に出てくる場所

という表にして、先に作っておきます。

`2^20 × 20` ≒ 2000万回です。答えは、作れる S の要素の個数の最大の2倍です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
7
1 3 3 1 2 2 1
```

出力
```text
4
```

3 3 2 2 です（1 1 2 2 も作れます）。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, A = data[0], data[1:]
    K = 20
    END = N + 1  # 作れない印
    # after[c * (N + 2) + i] = i 番目より後ろで、c が 2 回目に出る場所
    w = N + 2
    after = [END] * (K * w)
    first = [END] * K
    second = [END] * K
    for i in range(N - 1, -1, -1):  # i 番目（1 から）より後ろ = 0 から数えて i 以後
        a = A[i] - 1
        second[a] = first[a]
        first[a] = i + 1
        for c in range(K):
            after[c * w + i] = second[c]
    dp = [END] * (1 << K)
    dp[0] = 0
    best = 0
    for S in range(1 << K):
        p = dp[S]
        if p == END:
            continue
        n = 0
        base = p
        bit = 1
        for c in range(K):
            if S & bit:
                n += 1
            else:
                q = after[base]
                if q < dp[S | bit]:
                    dp[S | bit] = q
            base += w
            bit += bit
        if n > best:
            best = n
    print(2 * best)


main()
```

計算量：O((2^K + N) K)

## 間違えやすいところ

- 同じ値の2つの間に、他の値を選んで入れることはできません。

## 覚えておきたいこと

種類が 20 くらいなら、**使った集合 → 一番早い終わり**のビット DP。
