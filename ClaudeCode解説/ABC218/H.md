# ABC218 H - Red and Blue Lamps

[問題ページ](https://atcoder.jp/contests/abc218/tasks/abc218_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：選んだものを取り消せる貪欲法**

## 問題の要約

N 個のランプのうち、ちょうど R 個を赤、残りを青にします。隣同士の色が違うと A_i の報酬です。報酬の最大値を求めてください。

- N ≤ 2×10^5

## 考え方

### 隣り合わない赤

赤と青は入れ替えても同じなので、R が半分以下になるようにします。すると、**赤が隣り合わない**ように置くのが最善だと知られています。

ランプ i を赤にすると、両隣との報酬 `B_i = A_{i−1} + A_i` がもらえます。だから、「隣り合わない R 個を選んで、B の合計を最大に」という問題になります。

### 取り消せる貪欲法

一番大きい B を選びたいですが、後で「やっぱりこれをやめて、**両隣の2つを選ぶ**方がよい」となるかもしれません。

そこで、x を選んだら、x と両隣（l, r）を1つにまとめ、値が `B_l + B_r − B_x` の新しいランプに置き換えます。これを後で選ぶことが、「x をやめて l と r を選ぶ」ことになります。

どちらの場合も、選ぶ個数はちょうど1つ増えます。これを R 回繰り返します。最大を取り出すのに**ヒープ**、両隣を知るのに**リスト（前と次の番号）**を使います。

端では片方の隣がないので、「とても小さい値」のランプを置いておきます。

## 小さい例で確認

入力
```text
4 2
3 5 4
```

出力
```text
12
```

2番目と4番目を赤にすると、全部の隣が違う色で 3+5+4 = 12 です。

## コード

```python
from heapq import heapify, heappush, heappop

N, R = map(int, input().split())
A = [0] + list(map(int, input().split())) + [0]
R = min(R, N - R)

MINUS = -10**18
B = [MINUS] + [A[i] + A[i + 1] for i in range(N)] + [MINUS]
before = list(range(-1, N + 1))
after = list(range(1, N + 3))
gone = [False] * (N + 2)
heap = [(-B[i], i) for i in range(1, N + 1)]
heapify(heap)

ans = 0
for _ in range(R):
    while True:
        value, i = heappop(heap)
        if not gone[i] and B[i] == -value:
            break
    ans += B[i]
    l, r = before[i], after[i]
    # l, i, r を 1 つにまとめる
    B[i] = B[l] + B[r] - B[i]
    if l > 0:
        gone[l] = True
        before[i] = before[l]
        after[before[l]] = i
    if r <= N:
        gone[r] = True
        after[i] = after[r]
        before[after[r]] = i
    if l == 0 or r == N + 1:
        B[i] = MINUS  # 片方の隣がないので、取り消せない
    heappush(heap, (-B[i], i))
print(ans)
```

計算量：O(N log N)

## 間違えやすいところ

- 値が変わった後の、古い情報がヒープに残っています。取り出したときに確認して捨てます。

## 覚えておきたいこと

「隣り合わない K 個」の最大は、**選んだものを後で取り消せる**ようにした貪欲法。
