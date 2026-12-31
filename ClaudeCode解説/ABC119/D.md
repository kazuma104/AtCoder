# ABC119 D - Lazy Faith

[問題ページ](https://atcoder.jp/contests/abc119/tasks/abc119_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二分探索 + 場合分け**

## 問題の要約

直線上に A 社の神社と B 軒の寺があります。地点 x から出発して、神社と寺を1つずつ訪れる最短距離を、Q 回答えてください。

- A, B, Q ≤ 10^5

## 考え方

行く候補は、x の**左の一番近い神社・右の一番近い神社**と、**左の一番近い寺・右の一番近い寺**だけです。二分探索ですぐに見つかります。

神社 S と寺 T の組は 2×2 = 4 通りです。それぞれで、先に S に行くか T に行くかの2通りがあります。

```
|x − S| + |S − T|  または  |x − T| + |S − T|
```

全部で8通りの最小値が答えです。

両端に、とても遠い所（−∞ と +∞）を入れておくと、「左にない」「右にない」場合の処理がいりません。

## 小さい例で確認

入力
```text
2 2 2
10
50
20
70
15
60
```

出力
```text
15
30
```

15 からは、10 に行って 20 へ行くと 5+10 = 15。60 からは、70 と 50 で 10+20 = 30 です。

## コード

```python
import sys
from bisect import bisect_left
input = sys.stdin.readline

A, B, Q = map(int, input().split())
INF = 10**12
s = [-INF] + [int(input()) for _ in range(A)] + [INF]
t = [-INF] + [int(input()) for _ in range(B)] + [INF]

for _ in range(Q):
    x = int(input())
    i = bisect_left(s, x)
    j = bisect_left(t, x)
    best = INF
    for S in (s[i - 1], s[i]):
        for T in (t[j - 1], t[j]):
            best = min(best, min(abs(x - S), abs(x - T)) + abs(S - T))
    print(best)
```

計算量：O(Q log(A + B))

## 間違えやすいところ

- INF が小さいと、本当の答えより小さくなってしまうことがあります。十分大きくします。

## 覚えておきたいこと

一番近いものは、**左の1つと右の1つ**だけを調べればよい。
