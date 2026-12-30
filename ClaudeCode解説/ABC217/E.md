# ABC217 E - Sorting Queries

[問題ページ](https://atcoder.jp/contests/abc217/tasks/abc217_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替えた部分とまだの部分**

## 問題の要約

列に、「最後に x を加える」「先頭を取り出して出力する」「全体を小さい順に並べ替える」という操作を行います。

- Q ≤ 2×10^5

## 考え方

毎回全部を並べ替えると遅いので、列を2つに分けて持ちます。

- 前の部分：もう並べ替えた数 → **ヒープ**
- 後ろの部分：並べ替えた後に加えた数 → **キュー**

操作は次のようになります。

- 加える → キューに入れる
- 取り出す → ヒープに何かあればヒープの最小、なければキューの先頭
- 並べ替える → キューの中身を全部ヒープに移す

1つの数がヒープに移るのは1回だけなので、全体で O(Q log Q) です。

## 小さい例で確認

入力
```text
5
1 4
1 2
3
1 1
2
```

出力
```text
2
```

並べ替えて 2, 4。その後ろに 1 が付くので、先頭は 2 です。

## コード

```python
import sys
from collections import deque
from heapq import heappush, heappop
input = sys.stdin.readline

front = []  # 並べ替えた部分
back = deque()  # まだの部分
for _ in range(int(input())):
    query = input().split()
    if query[0] == "1":
        back.append(int(query[1]))
    elif query[0] == "2":
        print(heappop(front) if front else back.popleft())
    else:
        while back:
            heappush(front, back.pop())
```

計算量：O(Q log Q)

## 間違えやすいところ

- 並べ替えた後に加えた小さい数は、まだ先頭には来ません。

## 覚えておきたいこと

「まとめて並べ替え」は、**並べ替え済みとまだ**に分けて持つ。
