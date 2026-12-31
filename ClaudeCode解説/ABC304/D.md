# ABC304 D - A Piece of Cake

[問題ページ](https://atcoder.jp/contests/abc304/tasks/abc304_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：イチゴのあるピースだけを数える**

## 問題の要約

長方形のケーキを、A 本の縦線と B 本の横線で切り分けます。1つのピースに載っているイチゴの個数の、最小値と最大値を答えてください。

- N, A, B ≤ 2×10^5

## 考え方

ピースの数は `(A + 1) × (B + 1)` で、最大約400億個なので、全部は調べられません。でも、イチゴのあるピースは多くても N 個です。

イチゴごとに、どのピースにあるかを**二分探索**で求めます。縦線の中で、イチゴの x より小さいものの個数と、横線の中で、y より小さいものの個数の組が、ピースの番号になります。

その組ごとの個数を数え、

- 最大：一番多いピースの個数
- 最小：イチゴのあるピースの種類が、全部のピースの数と同じなら、その中の最小。そうでなければ、イチゴのないピースがあるので **0**

## 小さい例で確認

入力
```text
7 6
5
6 1
3 1
4 2
1 5
6 2
2
2 5
2
3 4
```

出力
```text
0 2
```

右下のピースに (6,1), (6,2) の2個があります。

## コード

```python
import sys
from bisect import bisect
from collections import Counter
input = sys.stdin.readline

W, H = map(int, input().split())
N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
input()
A = list(map(int, input().split()))
input()
B = list(map(int, input().split()))
count = Counter((bisect(A, x), bisect(B, y)) for x, y in P)
pieces = (len(A) + 1) * (len(B) + 1)
print(min(count.values()) if len(count) == pieces else 0, max(count.values()))
```

計算量：O(N log(A + B))

## 間違えやすいところ

- 線は小さい順に与えられるので、並べ替えなくてよいです。

## 覚えておきたいこと

とても多い区画のうち、**物のある区画だけ**を辞書で数える。
