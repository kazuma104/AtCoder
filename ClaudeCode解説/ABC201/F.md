# ABC201 F - Insertion Sort

[問題ページ](https://atcoder.jp/contests/abc201/tasks/abc201_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：動かさない人を選ぶ**

## 問題の要約

1〜N の人が並んでいます。人 i を「好きな場所へ（A_i）」「左端へ（B_i）」「右端へ（C_i）」動かして、番号順に並べます。最小のコストを求めてください。

- N ≤ 2×10^5

## 考え方

### 使える操作の形

人 i を左端に動かしたとき、番号が i より小さい人は、その後さらに左へ動かさなければいけません。だから、番号について次のように分かれます。

- 1 〜 l 番：全員動かす（`min(A, B)`）
- r 〜 N 番：全員動かす（`min(A, C)`）
- その間：**動かさない**か、A で動かす

動かさない人は、番号順に、場所も左から右へ並んでいる必要があります。

### DP

`dp[i]` = 人 i を動かさないとき、1〜i 番を処理する最小のコスト。i の前に動かさない人について、

- いない → `min(A, B)` の、1〜i−1 番の合計
- j 番 → `dp[j] +（j+1 〜 i−1 番の A の合計）`。ただし、j の場所は i より左

2つ目は、A の累積和 SA を使って `(dp[j] − SA[j]) + SA[i−1]` と書けるので、「i より左の場所の中での、`dp[j] − SA[j]` の最小」が分かればよいです。これは**BIT**（最小値版）で求めます。

最後の動かさない人を i とすると、合計は `dp[i] +（i+1 番以降の min(A, C) の合計）` です。全員を動かす場合も忘れずにくらべます。

## 小さい例で確認

入力
```text
3
3 1 2
9 3 3
9 3 3
9 9 9
```

出力
```text
6
```

人3を動かさず、2、1 の順に左端へ動かして 3 + 3 = 6 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
place = [0] * (N + 1)
for i, p in enumerate(map(int, input().split()), 1):
    place[p] = i
SA = [0] * (N + 1)  # A の累積和
left = [0] * (N + 1)  # 1〜i 番を全部動かすコスト
move_right = [0] * (N + 2)
for i in range(1, N + 1):
    a, b, c = map(int, input().split())
    SA[i] = SA[i - 1] + a
    left[i] = left[i - 1] + min(a, b)
    move_right[i] = min(a, c)
right = move_right  # i〜N 番を全部動かすコスト
for i in range(N, 0, -1):
    right[i] += right[i + 1]

# 全員を動かす場合
best = min(left[i] + right[i + 1] for i in range(N + 1))

INF = 10**18
tree = [INF] * (N + 1)  # 最小値の BIT
for i in range(1, N + 1):
    low = INF
    x = place[i]
    while x > 0:
        low = min(low, tree[x])
        x -= x & -x
    cost = min(left[i - 1], low + SA[i - 1])
    best = min(best, cost + right[i + 1])
    value = cost - SA[i]
    x = place[i]
    while x <= N:
        tree[x] = min(tree[x], value)
        x += x & -x
print(best)
```

計算量：O(N log N)

## 間違えやすいところ

- 誰も動かさない人がいない（全員を動かす）場合も、あり得ます。

## 覚えておきたいこと

並べ替えのコストは、**動かさない人を選ぶ**と考える（最長増加部分列の仲間）。
