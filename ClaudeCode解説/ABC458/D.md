# ABC458 D - Chalkboard Median

[問題ページ](https://atcoder.jp/contests/abc458/tasks/abc458_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい半分と大きい半分に分けて持つ**

## 問題の要約

黒板に整数 X があります。2つの整数 A_i, B_i を書き加えて、中央値を答えることを、Q 回行ってください。

- Q ≤ 2×10^5

## 考え方

数を、**小さい半分**と**大きい半分**に分けて、2つの優先度付きキューに入れておきます。

- `low`：小さい方の半分。**一番大きい**ものをすぐに取り出せる
- `high`：大きい方の半分。**一番小さい**ものをすぐに取り出せる

low の個数を、いつも high より 1 つ多くしておけば、low の最大が中央値です。

2つの数 a, b を加えるときは、1つずつ、low に入れてから、low の最大を high に移します。その後、high の最小を1つ low にもどせば、個数がそろいます。

## 小さい例で確認

入力
```text
5 2
1 2
8 9
```

出力
```text
2
5
```

1, 2, 5 の中央は 2、1, 2, 5, 8, 9 の中央は 5 です。

## コード

```python
import sys
from heapq import heappush, heappop, heappushpop

data = list(map(int, sys.stdin.buffer.read().split()))
low = [-data[0]]  # 一番大きいものを取り出すため、マイナスにして入れる
high = []
out = []
for x in data[2:]:
    heappush(high, -heappushpop(low, -x))
    if len(high) == len(low) + 1:
        heappush(low, -heappop(high))
        out.append(-low[0])
print("\n".join(map(str, out)))
```

計算量：O(Q log Q)

## 間違えやすいところ

- 直接どちらかに入れると、小さい半分と大きい半分の関係がくずれることがあります。

## 覚えておきたいこと

増えていくデータの中央値は、**2つの優先度付きキュー**。
