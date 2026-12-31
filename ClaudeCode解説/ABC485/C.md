# ABC485 C - Different Neighbor

[問題ページ](https://atcoder.jp/contests/abc485/tasks/abc485_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ色が続くかたまりの、すぐ外が一番近い**

## 問題の要約

N 個の点が、座標 1〜N に並び、色 C_i がついています。点ごとに、違う色の点までの一番短い距離を求めてください。

- N ≤ 3×10^5

## 考え方

同じ色が続くかたまりを l〜r とします。この中の点から見ると、違う色の一番近い点は、かたまりの**すぐ左**（l − 1）か**すぐ右**（r + 1）です。

点 i の答えは、

```
min( i − (l − 1), (r + 1) − i )
```

です。左や右がはしで、点がないときは、もう片方だけにします。

## 小さい例で確認

入力
```text
5
1 1 2 2 2
```

出力
```text
2 1 1 2 3
```

点 5 から一番近い違う色は、点 2 です。

## コード

```python
N = int(input())
C = list(map(int, input().split()))
INF = 1 << 60
ans = []
l = 0
while l < N:
    r = l
    while r < N and C[r] == C[l]:
        r += 1
    left = l - 1 if l > 0 else -INF
    right = r if r < N else INF
    for i in range(l, r):
        ans.append(min(i - left, right - i))
    l = r
print(*ans)
```

計算量：O(N)

## 間違えやすいところ

- はしのかたまりでは、片方にしか違う色がありません。

## 覚えておきたいこと

「違うもので一番近いもの」は、**同じものが続くかたまり**ごとに考える。
