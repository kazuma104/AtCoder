# ABC253 C - Max - Min Query

[問題ページ](https://atcoder.jp/contests/abc253/tasks/abc253_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数の辞書と、両端のヒープ**

## 問題の要約

空の集まり S に対して、「x を1個加える」「x を最大 c 個取り除く」「最大値 − 最小値を答える」を Q 回行います。

- Q ≤ 2×10^5

## 考え方

数ごとの個数は、辞書 `count` で持ちます。

最大と最小をすぐに知るために、**ヒープ**を2つ使います（最小用と、マイナスにして入れる最大用）。

### 後でまとめて消す

取り除くときに、ヒープの途中から消すのは大変です。そこで、`count` だけを減らしておき、ヒープはそのままにします。

答えるときに、ヒープの一番上の数の個数が 0 なら、もういない数なので捨てます。これを、いる数が出てくるまで繰り返します（**遅延削除**）。

## 小さい例で確認

入力
```text
5
1 3
1 7
3
2 7 5
3
```

出力
```text
4
0
```

7 − 3 = 4、7 を消した後は 3 だけなので 0 です。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline

count = {}
smallest = []
largest = []
for _ in range(int(input())):
    query = list(map(int, input().split()))
    if query[0] == 1:
        x = query[1]
        if count.get(x, 0) == 0:
            heappush(smallest, x)
            heappush(largest, -x)
        count[x] = count.get(x, 0) + 1
    elif query[0] == 2:
        x, c = query[1], query[2]
        count[x] = max(0, count.get(x, 0) - c)
    else:
        while count[smallest[0]] == 0:  # もういない数を捨てる
            heappop(smallest)
        while count[-largest[0]] == 0:
            heappop(largest)
        print(-largest[0] - smallest[0])
```

計算量：O(Q log Q)

## 間違えやすいところ

- 取り除く個数 c が、今ある個数より多いことがあります。

## 覚えておきたいこと

ヒープから途中のものを消したいときは、**印だけ付けて、上に来たときに捨てる**。
