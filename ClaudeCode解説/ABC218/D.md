# ABC218 D - Rectangles

[問題ページ](https://atcoder.jp/contests/abc218/tasks/abc218_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：対角線の2点を決める**

## 問題の要約

平面の N 個の点から4つを選び、辺が軸に平行な長方形を作ります。何個できますか。

- N ≤ 2000

## 考え方

4点の選び方を全部試すと多すぎます。長方形は、**対角線の2点**（左下と右上）を決めると、残りの2点の場所も決まります。

左下 (x1, y1)、右上 (x2, y2)（x1 < x2、y1 < y2）を選び、(x1, y2) と (x2, y1) が点の集合にあるかを調べます。

2点の選び方は約200万〜400万通りです。1つの長方形に対して、「左下と右上」の組は1つだけなので、重なりません。

## 小さい例で確認

入力
```text
5
0 0
0 1
1 0
1 1
2 0
```

出力
```text
1
```

1×1 の正方形だけです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    points = sorted(zip(data[1::2], data[2::2]))
    exists = set(points)
    count = 0
    for i, (x1, y1) in enumerate(points):
        for x2, y2 in points[i + 1:]:
            if x1 < x2 and y1 < y2 and (x1, y2) in exists and (x2, y1) in exists:
                count += 1
    print(count)


main()
```

計算量：O(N²)

## 間違えやすいところ

- 対角線は2本あるので、向きを決めておかないと2倍に数えてしまいます。

## 覚えておきたいこと

長方形は、**対角の2点**で決まる。
