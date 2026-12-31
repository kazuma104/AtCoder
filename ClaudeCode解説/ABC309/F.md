# ABC309 F - Box in Box

[問題ページ](https://atcoder.jp/contests/abc309/tasks/abc309_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3辺を並べ替えて、1つずつ条件を減らす**

## 問題の要約

N 個の直方体の箱があります。回転してもよいとき、ある箱の3辺が、別の箱の3辺より全部大きくなる組があるか判定してください。

- N ≤ 2×10^5

## 考え方

まず、箱ごとに3辺を小さい順に並べ、`h ≤ w ≤ d` とします。回転してくらべるなら、小さい順同士をくらべるのが一番有利なので、これで回転を考えなくてよくなります。

調べたいのは、`h' < h`、`w' < w`、`d' < d` となる組です。

1. 箱を h の小さい順に見る → h の条件は「前に見たもの」になる
2. 前に見た箱の中で、`w' < w` のものの **d の最小値**を求める → それが d より小さければ Yes

2 は、「w の値を番号に直して、番号の小さい方からの最小値を求める」BIT で、O(log N) で計算できます。

### h が同じもの

h が同じ箱は、条件を満たしません。そこで、h が同じなら **w の大きい順**に見ます。すると、同じ h で前に見た箱の w は自分以上なので、`w' < w` に含まれません。

## 小さい例で確認

入力
```text
3
19 8 22
10 24 12
15 25 11
```

出力
```text
Yes
```

2番目 (10, 12, 24) と3番目 (11, 15, 25) です。

## コード

```python
import sys
input = sys.stdin.readline


def main():
    N = int(input())
    boxes = [sorted(map(int, input().split())) for _ in range(N)]
    boxes.sort(key=lambda b: (b[0], -b[1]))
    number = {w: i for i, w in enumerate(sorted({b[1] for b in boxes}), 1)}
    size = len(number)
    INF = 10**10
    tree = [INF] * (size + 1)  # 最小値の BIT
    for h, w, d in boxes:
        i = number[w] - 1
        while i > 0:
            if tree[i] < d:
                print("Yes")
                return
            i &= i - 1
        i = number[w]
        while i <= size:
            if d < tree[i]:
                tree[i] = d
            i += i & -i
    print("No")


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 「以上」ではなく「上回る」なので、同じ値はだめです。

## 覚えておきたいこと

3つの大小の条件は、**1つを並べ替え、1つを BIT の番号、1つを最小値**にして片付ける。
