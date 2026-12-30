# ABC330 F - Minimize Bounding  Square

[問題ページ](https://atcoder.jp/contests/abc330/tasks/abc330_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：縦と横は別々。外側から2つずつ組にする**

## 問題の要約

N 個の点を、上下左右に1ずつ、合わせて K 回まで動かせます。全部の点を囲む、軸に平行な正方形の1辺の長さを、最小でいくつにできますか。

- N ≤ 2×10^5、K ≤ 4×10^14

## 考え方

### 二分探索

長さ L にできるなら、それより長くてもできます。だから、L を**二分探索**します。

### 必要な回数

縦と横は別々に考えられます。x 座標だけを考えて、「幅 L の区間に全部入れるのに必要な回数」を求めます。

x を小さい順に並べ、一番小さいものと一番大きいもの、2番目に小さいものと2番目に大きいもの、… と、**外側から組**にします。1つの組の差が g なら、2つを合わせて `max(0, g − L)` 回は動かさなければなりません。

組は、外側ほど広く、内側は中に含まれています。だから、差が L より大きい組の全部に含まれ、L 以下の組を全部含むような区間が選べて、全部の組の最小が同時に実現できます。

numpy で計算すれば、1回の判定はすぐに終わります。

## 小さい例で確認

入力
```text
4 5
0 1
4 7
2 3
5 6
```

出力
```text
3
```

幅3なら、横に 2、縦に 3 で、5回です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, K = int(data[0]), int(data[1])
half = N // 2
gaps = []
for values in (np.sort(data[2::2]), np.sort(data[3::2])):
    gaps.append(values[::-1][:half] - values[:half])
gaps = np.concatenate(gaps)


def cost(L):
    return int(np.maximum(gaps - L, 0).sum())


low, high = -1, 10**9
while high - low > 1:
    L = (low + high) // 2
    if cost(L) <= K:
        high = L
    else:
        low = L
print(high)
```

計算量：O(N log N + N log 10^9)

## 間違えやすいところ

- N が奇数なら、真ん中の点は動かさなくてよいです。

## 覚えておきたいこと

「幅 L に集める回数」は、**外側から組にして、はみ出した分**を足す。
