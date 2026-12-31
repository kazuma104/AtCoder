# ABC375 B - Traveling Takahashi Problem

[問題ページ](https://atcoder.jp/contests/abc375/tasks/abc375_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：原点から原点まで**

## 問題の要約

原点から始めて、N 個の点を順に回り、原点にもどります。移動距離の合計を求めてください。

- N ≤ 2 × 10^5

## 考え方

今の場所を持ち、次の点までの距離を足していきます。最後に、原点までの距離も足します。

## 小さい例で確認

入力
```text
2
1 2
-1 0
```

出力
```text
6.0645
```

√5 + √8 + 1 です。

## コード

```python
import sys
from math import hypot

input = sys.stdin.readline
N = int(input())
x = y = 0
ans = 0
for _ in range(N):
    a, b = map(int, input().split())
    ans += hypot(a - x, b - y)
    x, y = a, b
print(ans + hypot(x, y))
```

計算量：O(N)

## 間違えやすいところ

- 最後に原点へもどる分を忘れないようにします。

## 覚えておきたいこと

距離は `math.hypot(横の差, 縦の差)`。
