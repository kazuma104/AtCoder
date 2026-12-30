# ABC490 E - Buying in Bulk, Little by Little

[問題ページ](https://atcoder.jp/contests/abc490/tasks/abc490_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番古いまとめ買いから終わらせる**

## 問題の要約

列 i に、T シャツが A_i 枚積まれています。1回のまとめ買いで、続いた K 列以下を選び、それぞれから 1 枚ずつ取ります。全部なくす最小の回数を求めてください。

- N ≤ 2×10^5、A_i ≤ 10^9

## 考え方

まとめ買いを「区間」と考えます。列 i をちょうど A_i 個の区間がおおうように、長さ K 以下の区間を、できるだけ少なく置く問題です。

左から順に、「今続いている区間」を、**始まった列の順**に持っておきます。列 i では、

1. 長さが K になった区間（始まりが i − K 以前）は、続けられないので終わらせる
2. 続いている区間が A_i より多ければ、多い分を終わらせる。このとき、**一番古いもの**を終わらせる（残り少ないものから終わらせるのが得）
3. 少なければ、足りない分だけ、新しい区間を始める。この個数が、買う回数に加わる

同じ列で始まった区間は、（始まった列、個数）でまとめて、両はしから取り出せるキューに入れます。1つの列で入れるのは 1 組なので、全部で O(N) です。

## 小さい例で確認

入力
```text
4 2
1 2 2 1
```

出力
```text
3
```

(1, 2), (2, 3), (3, 4) です。

## コード

```python
import sys
from collections import deque


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    queue = deque()  # （始まった列、個数）
    total = 0
    ans = 0
    for i in range(N):
        a = data[2 + i]
        if queue and queue[0][0] <= i - K:
            total -= queue.popleft()[1]
        while total > a:
            start, c = queue.popleft()
            if total - c >= a:
                total -= c
            else:
                queue.appendleft((start, c - (total - a)))
                total = a
        if total < a:
            queue.append((i, a - total))
            ans += a - total
            total = a
    print(ans)


main()
```

計算量：O(N)

## 間違えやすいところ

- T シャツがなくなった列は、選べません。だから、多くおおうこともできません。

## 覚えておきたいこと

区間でおおう問題は、左から見て、**足りなければ始め、多ければ古いものから終わらせる**。
