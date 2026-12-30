# ABC137 D - Summer Vacation

[問題ページ](https://atcoder.jp/contests/abc137/tasks/abc137_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：後ろの日から考える**

## 問題の要約

N 件のアルバイトがあり、働くと A_i 日後に B_i の報酬がもらえます。1日1件までで、M 日後までにもらえる報酬の最大値を求めてください。

- N, M ≤ 10^5

## 考え方

**後ろの日から**考えます。

締め切りの1日前（M−1 日後）に働くなら、選べるのは A = 1 のものだけです。その前の日なら A ≤ 2 のもの、……と、前の日にいくほど**選べるものが増えていきます**。

だから、残り日数を 1, 2, ..., M と増やしながら、

1. 新しく選べるようになったものを、候補に加える
2. 候補の中で、報酬が一番高いものを選ぶ

を繰り返します。一番高いものは、優先度付きキュー（`heapq`）ですぐに取り出せます。

## 小さい例で確認

入力
```text
3 2
1 5
2 7
2 9
```

出力
```text
14
```

残り1日では 5、残り2日では 9 を選んで 14 です。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M = map(int, input().split())
jobs = [[] for _ in range(M + 1)]  # jobs[a] = a 日後にもらえる報酬
for _ in range(N):
    A, B = map(int, input().split())
    if A <= M:
        jobs[A].append(B)

heap = []
total = 0
for days in range(1, M + 1):  # 残り日数
    for b in jobs[days]:
        heappush(heap, -b)  # 大きい順に取り出すため、符号を変える
    if heap:
        total -= heappop(heap)
print(total)
```

計算量：O(N log N)

## 間違えやすいところ

- 前の日から報酬の高いものを選ぶと、締め切りの近い日に選べるものがなくなってしまいます。

## 覚えておきたいこと

選べるものが減っていくときは、**逆から**見ると増えていく。
