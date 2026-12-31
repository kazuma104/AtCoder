# ABC228 H - Histogram

[問題ページ](https://atcoder.jp/contests/abc228/tasks/abc228_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：直線の最小値で速くするDP**

## 問題の要約

数列 A の要素を、1増やすたびに C_i 円かかります。最後に「値の種類の数 × X」円も払います。合計の最小値を求めてください。

- N ≤ 2×10^5

## 考え方

### 同じ値にまとめる

A の小さい順に並べます。まとめるグループは、並べた列の**続いた範囲**になり、その範囲の最大の値（右端の A）にそろえるのが最善です。

`dp[j]` = 最初の j 個を処理する最小の費用、とします。最後のグループを i+1 〜 j 番目とすると、

```
dp[j] = min over i ( dp[i] + X + A_j × (C の合計) − (A×C の合計) )
```

累積和 `SC`、`SAC` を使うと、

```
dp[j] = X + A_j × SC[j] − SAC[j] + min over i ( −SC[i] × A_j + dp[i] + SAC[i] )
```

### 直線の最小値

min の中は、「傾き `−SC[i]`、切片 `dp[i] + SAC[i]` の**直線**に、`A_j` を入れた値」です。

傾きは i が増えるほど小さくなり、A_j は増えていきます。だから、最小になり得る直線だけを列に残しておき、前から順に使えばよいです（**Convex Hull Trick**）。

- 直線を加えるとき：もう最小になれない、間の直線を取り除く
- 値を求めるとき：次の直線の方が小さければ、先頭を捨てて進む

## 小さい例で確認

入力
```text
3 5
1 1
2 1
10 1
```

出力
```text
11
```

1 を 2 に上げて 1 円、種類は 2 と 10 で 10 円です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, X = data[0], data[1]
    items = sorted(zip(data[2::2], data[3::2]))

    lines = [(0, 0)]  # (傾き, 切片)
    head = 0
    SC = SAC = 0
    dp = 0
    for a, c in items:
        SC += c
        SAC += a * c
        # 次の直線の方が小さい間、進む
        while head + 1 < len(lines) and \
                lines[head][0] * a + lines[head][1] >= lines[head + 1][0] * a + lines[head + 1][1]:
            head += 1
        m, b = lines[head]
        dp = X + a * SC - SAC + m * a + b
        # 新しい直線を加える
        m, b = -SC, dp + SAC
        while len(lines) - head >= 2:
            m1, b1 = lines[-2]
            m2, b2 = lines[-1]
            # 真ん中の直線が、最小になることがあるか
            if (b2 - b1) * (m1 - m) >= (b - b1) * (m1 - m2):
                lines.pop()
            else:
                break
        lines.append((m, b))
    print(dp)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 値を大きくしかできないので、グループは右端（最大）の値にそろえます。

## 覚えておきたいこと

「(i だけの数) × (j だけの数)」が入った DP は、**直線の最小値（Convex Hull Trick）**で速くなる。
