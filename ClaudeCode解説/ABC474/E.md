# ABC474 E - One Time Coupon

[問題ページ](https://atcoder.jp/contests/abc474/tasks/abc474_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：クーポンで買う個数を決めて、足りない分は一番安い商品**

## 問題の要約

N 種類の商品を、全部 1 回以上買います。商品 i は、「A_i 円で買って、クーポンを 1 枚もらう」か、「クーポン 1 枚と B_i 円で買う」ことができます。最小の合計金額を求めてください（N の合計は 2×10^5 以下）。

## 考え方

クーポンで買う商品の個数 k を、0〜N の全部で試します。

- どれをクーポンで買うか：得する額 `A_i − B_i` の**大きい順**に k 個
- クーポンは、現金で買った `N − k` 個の分しかもらえない。足りない `k − (N − k)` 枚は、**一番安い商品**を余分に現金で買って、手に入れる

だから、金額は

```
（A の合計） − （得する額の、大きい方から k 個） + max(0, 2k − N) × （A の最小）
```

です。先に現金の分を全部買えば、クーポンが足りなくなることはありません。

## 小さい例で確認

入力
```text
2
2
10 1
3 2
1
5 1
```

出力
```text
4
5
```

1つ目は、3 円で 1 枚もらい、10 円の商品を 1 円で買います。2つ目は、余分に買うと 6 円なので 5 円です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N = data[p]
        A = data[p + 1:p + 1 + 2 * N:2]
        B = data[p + 2:p + 2 + 2 * N:2]
        p += 1 + 2 * N
        gain = sorted([a - b for a, b in zip(A, B)], reverse=True)
        cheap = min(A)
        best = now = sum(A)
        for k in range(1, N + 1):
            now -= gain[k - 1]
            best = min(best, now + max(0, 2 * k - N) * cheap)
        out.append(best)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ商品を何回買ってもよいので、余分に買うのが得なことがあります。

## 覚えておきたいこと

2通りの選び方は、**片方の個数を決めて、差の大きい順**に選ぶ。
