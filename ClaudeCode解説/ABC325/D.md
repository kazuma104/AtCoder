# ABC325 D - Printing Machine

[問題ページ](https://atcoder.jp/contests/abc325/tasks/abc325_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：早く出てしまう商品から印字する**

## 問題の要約

N 個の商品が、時刻 T_i に印字機の範囲に入り、`T_i + D_i` に出ます。1マイクロ秒に1個だけ印字できます。最大で何個に印字できますか。

- N ≤ 2×10^5、時刻は 10^18 まで

## 考え方

時刻を1つずつ進めて、「今、範囲にある商品」のうち、**出る時刻が一番早いもの**に印字します。早く出るものを後回しにして得をすることはありません。

範囲にある商品の「出る時刻」を**ヒープ**に入れておきます。時刻 t に、

1. 入る時刻が t の商品を、全部ヒープに入れる
2. すでに出てしまった商品（出る時刻 < t）を捨てる
3. 残っていれば、一番早く出るものに印字する

時刻はとても大きいので、ヒープが空になったら、次の商品が入る時刻まで一気に進めます。すると、進む回数は 2N 回くらいで済みます。

## 小さい例で確認

入力
```text
5
1 1
1 1
2 1
1 2
1 4
```

出力
```text
4
```

時刻 1, 2, 3, 4 に1つずつ印字できます。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    items = sorted(zip(data[1::2], data[2::2]))
    N = len(items)
    heap = []
    i = 0
    t = 0
    ans = 0
    while i < N or heap:
        if not heap:
            t = max(t, items[i][0])
        while i < N and items[i][0] <= t:
            heappush(heap, items[i][0] + items[i][1])
            i += 1
        while heap and heap[0] < t:
            heappop(heap)
        if heap:
            heappop(heap)
            ans += 1
            t += 1
    print(ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 範囲から出る瞬間にも印字できるので、捨てるのは「出る時刻 < t」のものだけです。

## 覚えておきたいこと

締め切りのある仕事は、**締め切りの早いものから**。時刻が大きいときは、何もない時間を飛ばす。
