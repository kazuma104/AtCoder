# ABC376 E - Max × Sum

[問題ページ](https://atcoder.jp/contests/abc376/tasks/abc376_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最大の A を決めて、B の小さい K 個**

## 問題の要約

数列 A, B があります。K 個の番号を選んで、`（A の最大） × （B の合計）` を最小にしてください（テストケースは T 個、N の合計は 2×10^5 以下）。

## 考え方

A の小さい順に並べ、「A の最大は、今見ているもの以下」と決めます。すると、今までに見たものの中から、B の**小さい方から K 個**を選ぶのが一番よいです。

B の小さい K 個は、**優先度付きキュー**で持ちます。新しいものを入れて、K 個をこえたら、一番大きいものを捨てます。合計もいっしょに直していきます。

今見ている A が、選んだ K 個の中に入っていないこともあります。その場合の本当の最大は、もっと小さいので、値を大きめに計算しているだけです。その K 個は、前にもっと小さい値で計算してあるので、最小を取れば正しくなります。

## 小さい例で確認

入力
```text
1
3 2
3 7 6
9 2 4
```

出力
```text
42
```

A = 7, 6 と B = 2, 4 で 7 × 6 = 42 です。

## コード

```python
import sys
from heapq import heappush, heappushpop
input = sys.stdin.readline

for _ in range(int(input())):
    N, K = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    heap = []  # 選んだ B（マイナスにして、大きい順に取り出す）
    total = 0
    best = 10**18
    for a, b in sorted(zip(A, B)):
        total += b
        if len(heap) < K:
            heappush(heap, -b)
        else:
            total += heappushpop(heap, -b)
        if len(heap) == K:
            best = min(best, a * total)
    print(best)
```

計算量：O(N log N)

## 間違えやすいところ

- K 個そろうまでは、答えにできません。

## 覚えておきたいこと

「最大 × 合計」は、**最大を決めて**、残りを一番よくする。上から K 個は優先度付きキュー。
