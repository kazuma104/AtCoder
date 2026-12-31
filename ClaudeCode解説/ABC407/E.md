# ABC407 E - Most Valuable Parentheses

[問題ページ](https://atcoder.jp/contests/abc407/tasks/abc407_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前から順に、使えるものの中で一番大きいものを取る**

## 問題の要約

長さ 2N の数列 A に対して、長さ 2N の正しいかっこ列を選びます。`(` の場所の A の合計の最大を求めてください（テストケースは T 個、N の合計は 2×10^5 以下）。

## 考え方

正しいかっこ列になるのは、「どこまで見ても、`(` の個数が `)` の個数以上」のときです。言いかえると、**前から `2k − 1` 文字の中に、`(` が k 個以上**必要です（k = 1〜N）。

そこで、k = 1 から順に、「前から `2k − 1` 文字のうち、まだ選んでいないもの」の中で一番大きいものを、`(` に選びます。

- k = 1：1文字目だけなので、必ず `(`
- k が 1 増えると、候補が 2 個増える

一番大きいものを取り出すのは、**優先度付きキュー**を使えば O(log N) です。

## 小さい例で確認

入力
```text
1
3
400 500 200 100 300 600
```

出力
```text
1200
```

400、500、そして 200, 100, 300 の中の 300 を選びます。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N = data[p]
        A = data[p + 1:p + 1 + 2 * N]
        p += 1 + 2 * N
        heap = [-A[0]]
        ans = 0
        for k in range(N):
            if k > 0:
                heappush(heap, -A[2 * k - 1])
                heappush(heap, -A[2 * k])
            ans -= heappop(heap)
        print(ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 大きい順に N 個選ぶだけでは、正しいかっこ列にならないことがあります。

## 覚えておきたいこと

かっこ列の条件は、**「前から何文字のうち、何個以上」**に直すと、欲張りに選べる。
