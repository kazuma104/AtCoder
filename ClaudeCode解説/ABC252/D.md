# ABC252 D - Distinct Trio

[問題ページ](https://atcoder.jp/contests/abc252/tasks/abc252_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中の値で数える**

## 問題の要約

数列 A から3つ選ぶとき（場所の順は i<j<k）、3つの値が全部違うものは何通りですか。

- N, A_i ≤ 2×10^5

## 考え方

3つの場所を選べば、順番は自動的に決まります。だから、「値が全部違う3つの選び方」を数えればよいです。

3つの値を小さい順に並べ、**真ん中の値** v を決めます。すると、

```
(v より小さい数の個数) × (v の個数) × (v より大きい数の個数)
```

これを全部の v で足します。

## 小さい例で確認

入力
```text
4
3 1 4 1
```

出力
```text
2
```

v = 3 のとき、小さい 1 が2個、大きい 4 が1個で 2 通りです。

## コード

```python
from collections import Counter

N = int(input())
A = list(map(int, input().split()))
count = Counter(A)
smaller = 0
ans = 0
for v in sorted(count):
    c = count[v]
    ans += smaller * c * (N - smaller - c)
    smaller += c
print(ans)
```

計算量：O(N log N)

## 間違えやすいところ

- 3重ループでは間に合いません。

## 覚えておきたいこと

3つの組は、**真ん中を決めて**、左右の個数を掛ける。
