# ABC129 C - Typical Stairs

[問題ページ](https://atcoder.jp/contests/abc129/tasks/abc129_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：階段のDP**

## 問題の要約

N 段の階段を、1段か2段ずつ上ります。壊れた段は踏めません。上り方は何通りですか。10^9+7 で割った余りを求めてください。

- N ≤ 10^5

## 考え方

`dp[i]` を「i 段目に着く方法の数」とします。i 段目には、1つ下か2つ下から来るので、

```
dp[i] = dp[i−1] + dp[i−2]
```

壊れた段は `dp[i] = 0` とします。

## 小さい例で確認

入力
```text
4 1
2
```

出力
```text
1
```

1, 3, 4 段目の順に進む1通りだけです。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
broken = {int(input()) for _ in range(M)}

dp = [0] * (N + 1)
dp[0] = 1
for i in range(1, N + 1):
    if i not in broken:
        dp[i] = dp[i - 1] + (dp[i - 2] if i >= 2 else 0)
        dp[i] %= 10**9 + 7
print(dp[N])
```

計算量：O(N)

## 間違えやすいところ

- i = 1 のとき `dp[-1]` を見てしまわないようにします。
- 壊れた段をリストで調べると遅いので、集合を使います。

## 覚えておきたいこと

「何通り」の DP は、**1つ前の場所の数を足す**。
