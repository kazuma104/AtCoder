# ABC210 D - National Railway

[問題ページ](https://atcoder.jp/contests/abc210/tasks/abc210_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：片方の駅を先に選ぶ**

## 問題の要約

H×W のマスから2つ選んで駅を作り、線路で結びます。費用は「2つのマスの値段 + C × マンハッタン距離」です。最小の費用を求めてください。

- H, W ≤ 1000

## 考え方

2つの駅のうち、上にある方を先に選ぶとします。まずは、もう1つが**右下**（同じ行・列も含む）にある場合を考えます。

`near[i][j]` = 「(i, j) かその左上に1つ目の駅を作り、(i, j) まで線路を引いたときの最小の費用」とすると、

```
near[i][j] = min(A[i][j], near[i−1][j] + C, near[i][j−1] + C)
```

2つ目の駅を (i, j) に作るなら、1つ目は上か左から来るので、`A[i][j] + min(near[i−1][j], near[i][j−1]) + C` です。

もう1つが**左下**にある場合は、マス目を左右に反転して、同じ計算をもう1回行います。

## 小さい例で確認

入力
```text
2 2 1
1 9
9 1
```

出力
```text
4
```

1 + 1 + 1×2 = 4 です。

## コード

```python
import sys


def solve(A, W, C):
    INF = 10**18
    best = INF
    near = [INF] * W
    for row in A:
        left = INF
        for j in range(W):
            come = min(near[j], left) + C  # 1つ目の駅からここまで
            a = row[j]
            if come + a < best:
                best = come + a
            left = near[j] = min(a, come)
    return best


def main():
    input = sys.stdin.readline
    H, W, C = map(int, input().split())
    A = [list(map(int, input().split())) for _ in range(H)]
    flipped = [row[::-1] for row in A]  # 左右を反転
    print(min(solve(A, W, C), solve(flipped, W, C)))


main()
```

計算量：O(HW)

## 間違えやすいところ

- 2つの駅は違うマスにする必要があります。
- 左右の反転を忘れると、右上と左下の組を見逃します。

## 覚えておきたいこと

マンハッタン距離の最小は、**向きを決めて DP** し、反転してもう1回。
