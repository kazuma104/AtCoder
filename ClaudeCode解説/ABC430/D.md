# ABC430 D - Neighbor Distance

[問題ページ](https://atcoder.jp/contests/abc430/tasks/abc430_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：逆から見て、連結リストから人を取り除く**

## 問題の要約

数直線の 0 に人 0 がいます。人が1人ずつ来て、場所 X_i に立ちます。来るたびに、全員についての「一番近い人までの距離」の合計を答えてください。

- N ≤ 5×10^5

## 考え方

人が増えるとき、「どこに入るか」を探すのは少し大変です。そこで、**最後から逆に**、人を1人ずつ取り除きます。

全員を場所の順に並べ、左隣と右隣を覚えておきます（**連結リスト**）。1人を取り除くのは、左隣と右隣をつなぐだけです。

人 v の一番近い人までの距離は、左隣との距離と右隣との距離の小さい方です。v を取り除くとき、変わるのは、v、左隣、右隣の3人だけです。

1. 左隣と右隣の、今までの距離を合計から引き、v の距離も引く
2. つなぎ直す
3. 左隣と右隣の、新しい距離を足す

## 小さい例で確認

入力
```text
3
5
2
7
```

出力
```text
10
7
8
```

最後は 0, 2, 5, 7 で、距離は 2, 2, 2, 2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    X = [0] + data[1:N + 1]
    order = sorted(range(N + 1), key=X.__getitem__)
    INF = 1 << 60
    # N + 1 と N + 2 は、とても遠い所の仮の人
    X += [-INF, INF]
    left = [0] * (N + 3)
    right = [0] * (N + 3)
    before = N + 1
    for v in order:
        left[v] = before
        right[before] = v
        before = v
    right[before] = N + 2
    left[N + 2] = before
    near = [min(X[v] - X[left[v]], X[right[v]] - X[v]) for v in range(N + 1)] + [0, 0]
    total = sum(near)
    ans = []
    for v in range(N, 0, -1):
        ans.append(total)
        l, r = left[v], right[v]
        total -= near[v]
        right[l] = r
        left[r] = l
        for u in (l, r):
            if u <= N:
                d = min(X[u] - X[left[u]], X[right[u]] - X[u])
                total += d - near[u]
                near[u] = d
    print("\n".join(map(str, reversed(ans))))


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 0 人だけになるときは、答えなくてよいです。

## 覚えておきたいこと

「順に増える」問題は、**逆から消していく**と、連結リストで簡単になることがある。
