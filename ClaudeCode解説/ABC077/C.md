# ABC077 C - Snuke Festival

[問題ページ](https://atcoder.jp/contests/abc077/tasks/arc084_a) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中を固定 + 二分探索**

## 問題の要約

上・中・下の部品が N 個ずつあります。大きさが「上 < 中 < 下」となる組み合わせは何通りありますか。

- N ≤ 10^5

## 考え方

3つを全部試すと 10^15 通りです。**真ん中の部品を固定**すると、上と下は別々に数えられます。

中の大きさが b のとき、

- b より小さい上の部品の個数
- b より大きい下の部品の個数

を掛ければ、その b での組の数です。

A と C を並べ替えておけば、個数は二分探索ですぐに求まります。

- `bisect_left(A, b)`：b より小さいものの個数
- `N − bisect_right(C, b)`：b より大きいものの個数

## 小さい例で確認

入力
```text
2
1 5
2 4
3 6
```

出力
```text
3
```

b = 2：上は1個（1）、下は2個（3, 6）で2通り。b = 4：上は1個、下は1個で1通り。合計3通りです。

## コード

```python
from bisect import bisect_left, bisect_right

N = int(input())
A = sorted(map(int, input().split()))
B = list(map(int, input().split()))
C = sorted(map(int, input().split()))

print(sum(bisect_left(A, b) * (N - bisect_right(C, b)) for b in B))
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ大きさは不可です。`bisect_left` と `bisect_right` を使い分けます。

## 覚えておきたいこと

3つの組は、**真ん中を固定**すると左右が独立になる。
