# ABC037 D - 経路

[問題ページ](https://atcoder.jp/contests/abc037/tasks/abc037_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：順番を決めて DP**

## 問題の要約

H×W のマスに整数が書かれています。好きなマスから始めて、上下左右の「**より大きい**数のマス」へ好きなだけ動けます。経路は何通りか、10^9+7 で割った余りを求めてください（動かないのも1通り）。

- H, W ≤ 1000

## 考え方

### DP を作る

`dp[マス]` を「そのマスから始まる経路の数」とします。

```
dp[マス] = 1 + （隣の、より大きいマスの dp の合計）
```

1 は「動かない」の分です。全部のマスの dp を足すと答えになります。

### 計算する順番

あるマスを計算するには、より大きい隣のマスが先に決まっている必要があります。だから、**数の大きいマスから順に**計算します。動ける向きは必ず大きい方なので、ぐるぐる回ってしまうこともありません。

### 高速化

マスは100万個あります。周りを「とても大きい数で dp が 0」のマスで囲み、1次元の配列にすると、端の確認が不要になります。

## 小さい例で確認

入力
```text
2 2
1 2
3 4
```

出力
```text
10
```

dp は 4 → 1、3 → 1+1 = 2、2 → 1+1 = 2、1 → 1+2+2 = 5 です。合計は 1+2+2+5 = 10 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W = data[0], data[1]
    MOD = 10**9 + 7
    width = W + 2
    # 周りを、大きい数(dp は 0)で囲む
    BIG = 10**9 + 1
    a = [BIG] * (width * (H + 2))
    cells = []
    for i in range(H):
        begin = (i + 1) * width + 1
        a[begin:begin + W] = data[2 + i * W:2 + (i + 1) * W]
        cells.extend(range(begin, begin + W))

    cells.sort(key=a.__getitem__, reverse=True)  # 数の大きい順
    dp = [0] * len(a)
    total = 0
    for v in cells:
        x = a[v]
        ways = 1
        if a[v - 1] > x:
            ways += dp[v - 1]
        if a[v + 1] > x:
            ways += dp[v + 1]
        if a[v - width] > x:
            ways += dp[v - width]
        if a[v + width] > x:
            ways += dp[v + width]
        ways %= MOD
        dp[v] = ways
        total += ways
    print(total % MOD)


main()
```

計算量：O(HW log(HW))

## 間違えやすいところ

- 同じ数のマスへは動けません。`>=` ではなく `>` です。
- マスが多いので、提出は **PyPy** がおすすめです。

## 覚えておきたいこと

「大きい方へだけ動ける」なら、**値の順に並べて DP**。
