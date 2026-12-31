# ABC423 D - Long Waiting

[問題ページ](https://atcoder.jp/contests/abc423/tasks/abc423_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：帰る時刻の早い順に、席を空ける**

## 問題の要約

店には同時に K 人まで入れます。団体 i は時刻 A_i に来て、C_i 人で、入ってから B_i 後に帰ります。来た順に、入れるようになったらすぐに入ります。それぞれの団体が入る時刻を求めてください。

- N ≤ 3×10^5

## 考え方

団体は来た順に入るので、前の団体から順に決められます。

団体 i が入る時刻 t は、少なくとも「前の団体が入った時刻」と「A_i」の大きい方です。その時刻に席が足りなければ、**一番早く帰る団体**が帰るのを待ちます。

店にいる団体を、帰る時刻の小さい順に取り出せる**優先度付きキュー**に入れておきます。席が足りるまで取り出し、t をその帰る時刻まで進めます。

t より前に帰った団体が、まだキューに残っていることがありますが、必要になったときに取り出せばよく、t は大きくならないので、問題ありません。

## 小さい例で確認

入力
```text
4 10
30 100 5
40 100 4
50 100 3
60 100 2
```

出力
```text
30
40
130
130
```

3 番目は、1 番目が帰る 130 まで待ちます。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    heap = []
    people = 0
    t = 0
    out = []
    for i in range(2, 2 + 3 * N, 3):
        a, b, c = data[i], data[i + 1], data[i + 2]
        t = max(t, a)
        while people + c > K:
            end, d = heappop(heap)
            t = max(t, end)
            people -= d
        people += c
        heappush(heap, (t + b, c))
        out.append(t)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 後の団体は、席が空いていても、前の団体より先には入れません。

## 覚えておきたいこと

「次に終わるもの」を待つ問題は、**終わる時刻の優先度付きキュー**。
