# ABC141 D - Powerful Discount Tickets

[問題ページ](https://atcoder.jp/contests/abc141/tasks/abc141_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：優先度付きキュー**

## 問題の要約

N 個の品物を買います。割引券1枚で、品物の値段が半分（切り捨て）になります。M 枚の割引券を使ったときの、合計の最小値を求めてください。

- N, M ≤ 10^5

## 考え方

割引券は、**今一番高い品物**に使うのが、一番多く安くなります。1枚ずつ、そのとき一番高いものに使います。

一番高いものをすぐ取り出すために、優先度付きキュー（`heapq`）を使います。小さい方しか取り出せないので、符号を変えて入れます。

2枚続けて使っても、「半分にして切り捨て」を2回するのと「4で割って切り捨て」は同じ結果なので、1枚ずつ考えて大丈夫です。

## 小さい例で確認

入力
```text
3 3
2 13 8
```

出力
```text
9
```

13→6、8→4、6→3 で、2+3+4 = 9 です。

## コード

```python
from heapq import heapify, heapreplace

N, M = map(int, input().split())
heap = [-int(a) for a in input().split()]
heapify(heap)
for _ in range(M):
    largest = -heap[0]
    heapreplace(heap, -(largest // 2))
print(-sum(heap))
```

計算量：O(N + M log N)

## 間違えやすいところ

- マイナスの数のまま `//` で割ると、切り捨ての向きが変わります。いったんプラスに戻します。

## 覚えておきたいこと

「いつも一番大きいものを使う」ときは、**優先度付きキュー**。
