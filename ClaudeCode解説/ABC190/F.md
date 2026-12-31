# ABC190 F - Shift and Inversions

[問題ページ](https://atcoder.jp/contests/abc190/tasks/abc190_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つ動かしたときの変化**

## 問題の要約

0〜N−1 を並べ替えた列があります。先頭を最後に回していった N 通りの列について、それぞれの転倒数を求めてください。

- N ≤ 3×10^5

## 考え方

**転倒数**とは、「前にある数の方が大きい」ペアの数です。

### 最初の転倒数

左から順に数を見て、「今までに出た、自分より大きい数」を BIT で数えます。

### 先頭 a を最後に動かす

- a が先頭のとき、a より小さい数（a 個）は全部後ろにあるので、転倒が a 個ありました → なくなる
- a が最後に行くと、a より大きい数（N−1−a 個）が全部前にあるので、転倒が増える

だから、転倒数は `(N − 1 − a) − a` だけ変わります。1回が O(1) です。

## 小さい例で確認

入力
```text
3
0 2 1
```

出力
```text
1
3
1
```

列は 0 2 1 → 2 1 0 → 1 0 2 と変わります。転倒数は 1 → 1+(2−0) = 3 → 3+(0−2) = 1 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))

tree = [0] * (N + 1)
inversions = 0
for i, a in enumerate(A):
    smaller = 0  # 今までに出た、a より小さい数の個数
    x = a
    while x > 0:
        smaller += tree[x]
        x -= x & -x
    inversions += i - smaller
    x = a + 1
    while x <= N:
        tree[x] += 1
        x += x & -x

for a in A:
    print(inversions)
    inversions += (N - 1 - a) - a
```

計算量：O(N log N)

## 間違えやすいところ

- 毎回数え直すと、O(N² log N) になります。

## 覚えておきたいこと

少しだけ変わる列は、**前の答えからの差**で計算する。
