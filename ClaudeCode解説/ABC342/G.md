# ABC342 G - Retroactive Range Chmax

[問題ページ](https://atcoder.jp/contests/abc342/tasks/abc342_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：区間に「取り消せるヒープ」を持たせる**

## 問題の要約

数列 A に対して、「l〜r 番目を max(A_i, x) に変える」「i 回目の操作を取り消す」「A_i の今の値を答える」を Q 回行ってください。

- N, Q ≤ 2×10^5

## 考え方

**セグメント木**のそれぞれの区間に、「その区間全体に行われた x」を集めておきます。

- 操作1：範囲 [l, r] を O(log N) 個の区間に分け、それぞれの集まりに x を加える
- 操作2：同じ区間の集まりから、x を取り除く
- 操作3：場所 i を含む区間（下から上まで O(log N) 個）の最大値と、A_i の中で一番大きいものを答える

### 集まりの持ち方

最大値がすぐに分かり、取り除きもできる集まりが必要です。**ヒープ**に (x, 操作の番号) を入れておき、取り消しでは、「この番号は取り消した」と印を付けるだけにします。最大値を見るときに、取り消されたものが一番上にあれば捨てます。

ヒープに入れる回数は、全部で O(Q log N) 回です。

x と番号は、1つの整数 `x × 2^18 + 番号` にまとめると速くなります。

## 小さい例で確認

入力
```text
6
2 7 1 8 2 8
15
3 1
3 3
3 4
1 1 5 4
3 1
3 3
3 4
1 3 6 9
3 1
3 3
3 4
2 4
3 1
3 3
3 4
```

出力
```text
2
1
8
4
4
8
4
9
9
2
9
9
```

公式の例と同じです。4回目の操作を取り消すと、A_1 は 2 にもどります。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:N + 1]
    Q = data[N + 1]
    size = 1
    while size < N:
        size *= 2
    heaps = [[] for _ in range(2 * size)]
    cancelled = [False] * (Q + 1)
    MASK = (1 << 18) - 1
    out = []
    p = N + 2
    for q in range(1, Q + 1):
        t = data[p]
        if t == 1:
            l = data[p + 1] - 1 + size
            r = data[p + 2] + size
            # 小さい順のヒープなので、マイナスにする
            key = -(data[p + 3] << 18 | q)
            while l < r:
                if l & 1:
                    heappush(heaps[l], key)
                    l += 1
                if r & 1:
                    r -= 1
                    heappush(heaps[r], key)
                l >>= 1
                r >>= 1
            p += 4
        elif t == 2:
            cancelled[data[p + 1]] = True
            p += 2
        else:
            i = data[p + 1] - 1
            best = A[i]
            i += size
            while i:
                h = heaps[i]
                while h and cancelled[-h[0] & MASK]:
                    heappop(h)
                if h and -h[0] >> 18 > best:
                    best = -h[0] >> 18
                i >>= 1
            out.append(best)
            p += 2
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log² N)

## 間違えやすいところ

- 値を直接変えてしまうと、取り消したときに元にもどせません。

## 覚えておきたいこと

取り消しがある範囲の操作は、**区間ごとに集まりを持ち、取り消しは印だけ**付ける。
