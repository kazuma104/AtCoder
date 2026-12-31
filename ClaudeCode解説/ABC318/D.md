# ABC318 D - General Weighted Max Matching

[問題ページ](https://atcoder.jp/contests/abc318/tasks/abc318_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい番号の頂点の相手を決めていく**

## 問題の要約

N 頂点の完全グラフ（辺に重みがある）から、端の頂点が重ならないように辺を選び、重みの合計を最大にしてください。

- N ≤ 16

## 考え方

「もう使った頂点の集合」を**ビット**で表し、`best[集合]` = その集合の残りの頂点だけで作れる最大、とします。

まだ使っていない頂点のうち、**一番番号の小さいもの** i について、

- i を使わない
- i と、まだ使っていない j を組にする

のどちらかを選びます。いつも一番小さいものから決めれば、同じ組み合わせを何度も調べずに済みます。

状態は `2^16` = 65536 個、選び方は16通り以下です。

## 小さい例で確認

入力
```text
4
1 5 4
7 8
6
```

出力
```text
13
```

(1,3) と (2,4) で 5 + 8 です。

## コード

```python
def main():
    N = int(input())
    D = [[0] * N for _ in range(N)]
    for i in range(N - 1):
        for j, d in enumerate(map(int, input().split()), i + 1):
            D[i][j] = d
    full = (1 << N) - 1
    best = [0] * (1 << N)
    for used in range(full - 1, -1, -1):
        i = 0
        while used >> i & 1:
            i += 1
        with_i = used | 1 << i
        top = best[with_i]  # i を使わない
        for j in range(i + 1, N):
            if not used >> j & 1:
                x = D[i][j] + best[with_i | 1 << j]
                if x > top:
                    top = x
        best[used] = top
    print(best[0])


main()
```

計算量：O(2^N × N)

## 間違えやすいところ

- N が奇数のときは、必ず1つ余ります。「使わない」も選べるようにします。

## 覚えておきたいこと

組を作る問題は、**一番小さい番号のものの相手**を決めていくと、重なりなく調べられる。
