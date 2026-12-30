# ABC462 C - Not Covered Points

[問題ページ](https://atcoder.jp/contests/abc462/tasks/abc462_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：X の順に見て、Y の最小が変わる回数**

## 問題の要約

N 個の点 (X_i, Y_i) があります（X も Y も順列）。左下が (0, 0)、右上が点 i の長方形の内部に、ほかの点が1つもないような i の個数を求めてください。

- N ≤ 3×10^5

## 考え方

点 j が長方形の内部にあるのは、`X_j < X_i` かつ `Y_j < Y_i` のときです。

点を **X の小さい順**に見ます。今までに見た点は、全部 X が小さいので、その中の **Y の最小**が、自分の Y より小さければ、だめです。

だから、「今までの Y の最小より小さい点」の個数を数えます。

## 小さい例で確認

入力
```text
4
1 3
2 4
3 1
4 2
```

出力
```text
2
```

点 1 と点 3 です。

## コード

```python
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
points = sorted(zip(data[1::2], data[2::2]))
low = 10**9
ans = 0
for x, y in points:
    if y < low:
        ans += 1
        low = y
print(ans)
```

計算量：O(N log N)

## 間違えやすいところ

- 点 i 自身は、長方形の角にあるので、内部に入りません。

## 覚えておきたいこと

「両方小さいものがあるか」は、**片方で並べて、もう片方の最小**を持つ。
