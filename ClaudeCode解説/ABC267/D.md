# ABC267 D - Index × A(Not Continuous ver.)

[問題ページ](https://atcoder.jp/contests/abc267/tasks/abc267_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：選んだ個数を状態にする**

## 問題の要約

数列 A から、順番を変えずに M 個を選んで B とします（続いていなくてもよい）。`1×B_1 + … + M×B_M` の最大値を求めてください。

- M ≤ N ≤ 2000

## 考え方

`dp[j]` = 今までに j 個選んだときの、式の値の最大、とします。

次の数 a を選ぶと、j+1 個目なので `(j + 1) × a` が足されます。選ばなければ、そのままです。

```
dp[j+1] = max(dp[j+1], dp[j] + (j+1) × a)
```

1つの数を2回使わないように、j の**大きい方から**更新します。

計算は `N × M` = 400万回です。

## 小さい例で確認

入力
```text
4 2
5 4 -1 8
```

出力
```text
21
```

5×1 + 8×2 = 21 です。

## コード

```python
def main():
    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    INF = 10**18
    dp = [-INF] * (M + 1)
    dp[0] = 0
    for a in A:
        for j in range(M, 0, -1):
            x = dp[j - 1] + j * a
            if x > dp[j]:
                dp[j] = x
    print(dp[M])


main()
```

計算量：O(NM)

## 間違えやすいところ

- まだ選べない個数の値は、0 ではなく、とても小さい値にしておきます。

## 覚えておきたいこと

「何個目に選ぶか」で値が変わるなら、**選んだ個数を DP の状態**にする。
