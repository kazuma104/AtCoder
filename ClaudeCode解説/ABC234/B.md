# ABC234 B - Longest Segment

[問題ページ](https://atcoder.jp/contests/abc234/tasks/abc234_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部の組の距離**

## 問題の要約

N 個の点から 2 つ選んだときの、距離の最大を求めてください。

- N ≤ 100

## 考え方

組は 4950 通りなので、全部調べます。平方根は最後に 1 回だけ計算すれば十分です。

## 小さい例で確認

入力
```text
3
0 0
0 1
1 1
```

出力
```text
1.4142135624
```

(0,0) と (1,1) です。

## コード

```python
from itertools import combinations

N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
best = max((a - c) ** 2 + (b - d) ** 2 for (a, b), (c, d) in combinations(P, 2))
print(best ** 0.5)
```

計算量：O(N²)

## 間違えやすいところ

- 平方根を取り忘れないようにします。

## 覚えておきたいこと

距離の大小は**2 乗のまま**くらべられる。
