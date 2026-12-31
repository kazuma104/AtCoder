# ABC234 G - Divide a Sequence

[問題ページ](https://atcoder.jp/contests/abc234/tasks/abc234_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最大と最小をスタックで管理**

## 問題の要約

数列を、続いた部分にいくつかに分けます。それぞれの部分の「最大 − 最小」を全部掛けます。全部の分け方についての合計を求めてください（998244353 で割った余り）。

- N ≤ 3×10^5

## 考え方

`dp[i]` = 最初の i 個の分け方についての合計、とします。最後の部分を j+1 〜 i 番目とすると、

```
dp[i] = Σ_j dp[j] × (最大(j+1〜i) − 最小(j+1〜i))
```

毎回全部の j を計算すると O(N²) です。そこで、

- `high` = Σ_j dp[j] × 最大(j+1〜i)
- `low` = Σ_j dp[j] × 最小(j+1〜i)

の2つの合計を、i を進めながら更新します。

### スタックで更新

新しい数 a が来ると、最大が a より小さかった j は、全部最大が a に変わります。

「最大が同じ j」をまとめて、(最大の値, dp の合計) の組にし、最大の大きい順に**スタック**に積んでおきます。a 以下の組を上から取り出し、まとめて「最大 a」の組にして積み直します。

それぞれの組は1回しか取り出されないので、全体で O(N) です。最小も同じです。

## 小さい例で確認

入力
```text
3
1 2 3
```

出力
```text
2
```

(1,2,3) が 2。それ以外は1個だけの部分があり、最大−最小が 0 です。

## コード

```python
def main():
    N = int(input())
    A = list(map(int, input().split()))
    MOD = 998244353
    dp = 1
    high = low = 0
    maxs, mins = [], []  # (値, dp の合計) のスタック
    for a in A:
        weight = dp  # 最大が a になる j の、dp の合計
        while maxs and maxs[-1][0] <= a:
            value, w = maxs.pop()
            high -= value * w
            weight += w
        maxs.append((a, weight))
        high = (high + a * weight) % MOD

        weight = dp
        while mins and mins[-1][0] >= a:
            value, w = mins.pop()
            low -= value * w
            weight += w
        mins.append((a, weight))
        low = (low + a * weight) % MOD

        dp = (high - low) % MOD
    print(dp)


main()
```

計算量：O(N)

## 間違えやすいところ

- スタックに積む前に、新しい j（1つ前の dp）を加えておきます。

## 覚えておきたいこと

「区間の最大・最小」が入った DP は、**同じ値になる所をスタックでまとめる**。
