# ABC038 D - プレゼント

[問題ページ](https://atcoder.jp/contests/abc038/tasks/abc038_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替え + LIS**

## 問題の要約

N 個の箱（縦 h、横 w）があります。縦も横も大きい箱の中にだけ入れられます（向きは変えない）。最大で何重の入れ子にできますか。

- N ≤ 10^5

## 考え方

### 横の順に並べる

横 w の小さい順に並べると、内側の箱は必ず前にあります。あとは縦 h が増えるように選べばよいので、**最長増加部分列（LIS）**の問題になります。

### 同じ w の扱い

同じ w の箱同士は入れ子にできません。ところが、w が同じで h が増えていると、間違って両方選んでしまいます。

そこで、**w が同じときは h の大きい順**に並べます。すると、同じ w の中では h が減っていくので、増加列に2つ入ることはありません。

### LIS

`tail[k]` に「長さ k+1 の増加列の、最後の値の最小値」を入れ、二分探索で更新します。

## 小さい例で確認

入力
```text
4
2 5
2 3
3 4
4 6
```

出力
```text
3
```

並べ替えると (2,5), (2,3), (3,4), (4,6) です。h は 5, 3, 4, 6 で、3, 4, 6 の3つが選べます。

## コード

```python
import sys
from bisect import bisect_left
input = sys.stdin.readline

N = int(input())
boxes = [tuple(map(int, input().split())) for _ in range(N)]
boxes.sort(key=lambda box: (box[0], -box[1]))  # w が同じなら h の大きい順

tail = []
for w, h in boxes:
    pos = bisect_left(tail, h)
    if pos == len(tail):
        tail.append(h)
    else:
        tail[pos] = h
print(len(tail))
```

計算量：O(N log N)

## 間違えやすいところ

- w が同じ箱を h の小さい順に並べると、答えが大きくなりすぎます。
- 同じ大きさの箱も入れられないので、`bisect_right` ではなく `bisect_left` です。

## 覚えておきたいこと

2つの条件があるときは、**片方で並べて、もう片方の LIS**。同じ値は逆順に。
