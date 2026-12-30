# ABC371 D - 1D Country

[問題ページ](https://atcoder.jp/contests/abc371/tasks/abc371_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二分探索で範囲を見つけて、累積和**

## 問題の要約

数直線上の N 個の村（座標 X_i、人数 P_i）について、「座標が L 以上 R 以下の村の人数の合計」を Q 回答えてください。

- N, Q ≤ 2×10^5

## 考え方

X は小さい順に並んでいるので、L 以上 R 以下の村は、連続する番号になります。

- 始まり：L 以上の最初の村（`bisect_left`）
- 終わり：R 以下の最後の村の次（`bisect_right`）

人数の**累積和**を作っておけば、合計は引き算1回です。

## 小さい例で確認

入力
```text
4
1 3 5 7
1 2 3 4
2
1 1
2 6
```

出力
```text
1
5
```

2つ目は、座標 3 と 5 の村で 2 + 3 = 5 です。

## コード

```python
import sys
from bisect import bisect_left, bisect_right
from itertools import accumulate
input = sys.stdin.readline

N = int(input())
X = list(map(int, input().split()))
P = [0] + list(accumulate(map(int, input().split())))
for _ in range(int(input())):
    l, r = map(int, input().split())
    print(P[bisect_right(X, r)] - P[bisect_left(X, l)])
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- ちょうど L や R の座標の村も入ります。

## 覚えておきたいこと

「範囲の合計」は、**二分探索で場所を見つけて、累積和**で引く。
