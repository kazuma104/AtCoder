# ABC439 E - Kite

[問題ページ](https://atcoder.jp/contests/abc439/tasks/abc439_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：片方で並べて、もう片方の最長増加部分列**

## 問題の要約

人 i は、地点 (A_i, 0) と凧 (B_i, 1) を線分で結びます。どの2本の線分も触れないように、できるだけ多くの人を選んでください。

- N ≤ 2×10^5

## 考え方

2本の線分が触れないのは、`A_i < A_j` かつ `B_i < B_j` のとき（またはその逆）だけです。同じ値があると、はしで触れてしまいます。

だから、A の小さい順に並べて、B が**真に増えていく**部分列の、一番長いものを求めればよいです（**最長増加部分列**）。

A が同じ人は、2人とも選べません。A が同じときは **B の大きい順**に並べておくと、増加部分列には自然に1人しか入りません。

最長増加部分列は、「長さ k の列の、最後の値の最小」を持って、二分探索で求めます。

## 小さい例で確認

入力
```text
4
1 5
2 3
2 4
3 6
```

出力
```text
2
```

B は 5, 4, 3, 6 の順に並びます。3, 6 などで長さは 2 です。

## コード

```python
import sys
from bisect import bisect_left

data = list(map(int, sys.stdin.buffer.read().split()))
people = sorted(zip(data[1::2], data[2::2]), key=lambda p: (p[0], -p[1]))
last = []
for a, b in people:
    i = bisect_left(last, b)
    if i == len(last):
        last.append(b)
    else:
        last[i] = b
print(len(last))
```

計算量：O(N log N)

## 間違えやすいところ

- B が同じ2人も、はしで触れるので選べません（`bisect_left` を使う）。

## 覚えておきたいこと

「2つの値がどちらも増える」ように選ぶ問題は、**片方で並べて、最長増加部分列**。同じ値は逆の順に。
