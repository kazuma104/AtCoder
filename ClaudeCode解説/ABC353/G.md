# ABC353 G - Merchant Takahashi

[問題ページ](https://atcoder.jp/contests/abc353/tasks/abc353_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左から来るか、右から来るかで最大を分ける**

## 問題の要約

町 1〜N が一直線に並んでいて、町 i から j への移動に `C × |i − j|` 円かかります。最初は町 1 にいて、M 回の市場（町 T_i で、参加すると P_i 円もらえる）が順に開かれます。もうけの最大値を求めてください。

- N, M ≤ 2×10^5

## 考え方

`dp[t]` = 今、町 t にいて、最後に参加した市場（か、最初の位置）がそこであるときの、もうけの最大とします。

市場 (t, p) に参加すると、

```
dp[t] = max_j ( dp[j] − C × |t − j| ) + p
```

です。絶対値を、j の位置で分けます。

- j ≤ t：`(dp[j] + C j) − C t`
- j ≥ t：`(dp[j] − C j) + C t`

だから、「1〜t の範囲での `dp[j] + C j` の最大」と「t〜N の範囲での `dp[j] − C j` の最大」が分かればよいです。

自分の町 j = t も候補に入るので、dp は大きくなるだけです。だから、範囲が端から始まる最大値を求める **BIT** が使えます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
6 3
4
5 30
2 10
4 25
2 15
```

出力
```text
49
```

町5（30 − 12）、町4（25 − 3）、町2（15 − 6）で 18 + 22 + 9 = 49 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, C, M = data[:3]
    INF = 1 << 60
    left = [-INF] * (N + 1)  # dp[j] + C j の、1 〜 j の最大
    right = [-INF] * (N + 1)  # dp[j] - C j の、j 〜 N の最大（逆順に入れる）

    def update(t, x):
        i, y = t, x + C * t
        while i <= N:
            if left[i] < y:
                left[i] = y
            i += i & -i
        i, y = N + 1 - t, x - C * t
        while i <= N:
            if right[i] < y:
                right[i] = y
            i += i & -i

    update(1, 0)
    best = 0
    for q in range(3, 3 + 2 * M, 2):
        t, p = data[q], data[q + 1]
        a = b = -INF
        i = t
        while i:
            if left[i] > a:
                a = left[i]
            i &= i - 1
        i = N + 1 - t
        while i:
            if right[i] > b:
                b = right[i]
            i &= i - 1
        x = max(a - C * t, b + C * t) + p
        if x > best:
            best = x
        update(t, x)
    print(best)


main()
```

計算量：O(N + M log N)

## 間違えやすいところ

- 1度も参加しないときのもうけは 0 です。

## 覚えておきたいこと

`−C|t − j|` のある DP は、**絶対値を左右に分けて**、範囲の最大値にする。
