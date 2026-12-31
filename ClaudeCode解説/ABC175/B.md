# ABC175 B - Making Triangle

[問題ページ](https://atcoder.jp/contests/abc175/tasks/abc175_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3本の組を全部試す**

## 問題の要約

N 本の棒から 3 本選びます。3 本の長さが全部違い、三角形を作れる選び方の数を求めてください。

- N ≤ 100

## 考え方

3 本の選び方は約 16 万通りなので、全部試します。

先に小さい順に並べておくと、選んだ 3 本は `a ≤ b ≤ c` となります。条件は、

- 全部違う：`a < b < c`
- 三角形になる：`a + b > c`（一番長い辺だけ調べればよい）

## 小さい例で確認

入力
```text
5
4 4 9 7 5
```

出力
```text
5
```

(4,9,7) が 2 通り、(4,7,5) が 2 通り、(9,7,5) が 1 通りです。

## コード

```python
from itertools import combinations

N = int(input())
L = sorted(map(int, input().split()))
ans = 0
for a, b, c in combinations(L, 3):
    if a < b < c and a + b > c:
        ans += 1
print(ans)
```

計算量：O(N³)

## 間違えやすいところ

- 同じ長さの違う棒を選ぶ場合は、別の選び方として数えます。

## 覚えておきたいこと

三角形の条件は、**短い 2 つの和 > 一番長い辺**。
