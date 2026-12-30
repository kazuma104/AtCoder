# ABC354 C - AtCoder Magics

[問題ページ](https://atcoder.jp/contests/abc354/tasks/abc354_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：強い順に見て、コストの最小とくらべる**

## 問題の要約

カード i の強さは A_i、コストは C_i です。「x の方が強くて、コストも低い」とき y を捨てます。最後に残るカードを答えてください。

- N ≤ 2×10^5、A も C も全部違う

## 考え方

カード y が残るのは、「y より強いカードの全部が、y よりコストが高い」ときです。

カードを**強い順**に並べて、今までに見た（自分より強い）カードの**コストの最小値**を持っておきます。自分のコストがそれより低ければ、残ります。

捨てられたカードも、最小値に入れてかまいません（それを捨てさせたカードの方が、もっとコストが低い）。

## 小さい例で確認

入力
```text
3
2 4
1 1
3 6
```

出力
```text
3
1 2 3
```

強いほどコストも高いので、全部残ります。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
cards = []
for i in range(1, N + 1):
    a, c = map(int, input().split())
    cards.append((a, c, i))
cards.sort(reverse=True)
low = 10**10
ans = []
for a, c, i in cards:
    if c < low:
        low = c
        ans.append(i)
ans.sort()
print(len(ans))
print(*ans)
```

計算量：O(N log N)

## 間違えやすいところ

- 答えは、番号の小さい順に出力します。

## 覚えておきたいこと

2つの値の両方で負けるものを捨てるには、**片方で並べて、もう片方の最小（最大）**を見る。
