# ABC219 H - Candles

[問題ページ](https://atcoder.jp/contests/abc219/tasks/abc219_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：これから消す本数を先に決める**

## 問題の要約

数直線の上に、火のついたろうそくが N 本あります。1分に1ずつ短くなります。座標 0 から動いて火を消していくとき、残る長さの合計の最大値を求めてください。

- N ≤ 300

## 考え方

### 時間を覚えない

消した時刻が分かれば残る長さが分かりますが、時刻は大きすぎて状態にできません。

そこで、「**これから消すろうそくの本数 k**」を先に決めておきます。1分進むと、これから消す k 本が全部1ずつ短くなるので、合計は k 減ります。つまり、距離 d だけ動くと `k × d` 減ると考えれば、時刻はいりません。

### 区間 DP

ろうそくを座標順に並べます（出発点も、長さ 0 のろうそくとして入れる）。訪れた場所はいつも**続いた区間**です。

`dp[l][r][左端か右端か][k]` = 区間 [l, r] を訪れて端にいて、これから k 本消すときの、合計の最大

次は、左隣か右隣へ動きます。着いたら、

- 消す → `+A`、k が1減る
- 消さない（もう燃え尽きるもの）→ そのまま

を選びます。k が 0 になれば終わりです。

長さの同じ区間と k を、numpy でまとめて計算します。

## 小さい例で確認

入力
```text
2
1 5
-1 2
```

出力
```text
4
```

1 で消して 4。もう1本は間に合いません。

## コード

```python
import numpy as np

N = int(input())
candles = [tuple(map(int, input().split())) for _ in range(N)]
candles.append((0, 0))  # 出発点
candles.sort()
start = candles.index((0, 0))
N += 1
X = np.array([x for x, a in candles], dtype=np.int64)
A = np.array([a for x, a in candles], dtype=np.int64)
k = np.arange(N + 1, dtype=np.int64)
MINUS = -10**17

# left[l][k] = 長さ length の区間 [l, l+length-1] の左端にいるとき
left = np.full((N, N + 1), MINUS, dtype=np.int64)
left[start] = 0  # これから消す本数は、自由に決めてよい
right = left.copy()
ans = 0


def arrive(before, distance, a):
    # before から distance 動いて、長さ a のろうそくに着く
    value = before - distance[:, None] * k
    result = value.copy()
    # 消すと k が 1 減る
    result[:, :-1] = np.maximum(result[:, :-1], value[:, 1:] + a[:, None])
    return np.maximum(result, MINUS)


for length in range(2, N + 1):
    n = N - length + 1  # 区間の数
    l = np.arange(n)
    r = l + length - 1
    # 左端 l へ動く（前の区間は [l+1, r]）
    new_left = np.maximum(
        arrive(left[1:n + 1], X[l + 1] - X[l], A[l]),
        arrive(right[1:n + 1], X[r] - X[l], A[l]))
    # 右端 r へ動く（前の区間は [l, r-1]）
    new_right = np.maximum(
        arrive(right[:n], X[r] - X[r - 1], A[r]),
        arrive(left[:n], X[r] - X[l], A[r]))
    left, right = new_left, new_right
    ans = max(ans, int(left[:, 0].max()), int(right[:, 0].max()))
print(ans)
```

計算量：O(N³)

## 間違えやすいところ

- 燃え尽きたろうそくを「消す」と合計がマイナスになりますが、「消さない」も選べるので、最大値には影響しません。

## 覚えておきたいこと

時間がかかるほど損をする問題は、**残りの個数を先に決めて**、動くたびに損を引く。
