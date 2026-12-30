# ABC212 D - Querying Multiset

[問題ページ](https://atcoder.jp/contests/abc212/tasks/abc212_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：足した合計だけを覚える**

## 問題の要約

袋にボールを入れる、全部のボールの数に X を足す、最小のボールを取り出す、という操作を行います。取り出した数を答えてください。

- Q ≤ 2×10^5

## 考え方

最小のものを取り出すので、**ヒープ**（優先度付きキュー）を使います。

「全部に X を足す」を本当に行うと、1回に最大20万回かかります。そこで、「**今までに足した合計**」だけを `add` として覚えておきます。

- 入れるとき：後から足される分だけを受け取れるように、`X − add` を入れる
- 取り出すとき：`ヒープの最小 + add` が本当の数

全員に同じ数を足しても、大小の順は変わらないので、ヒープはそのままで大丈夫です。

## 小さい例で確認

入力
```text
4
1 5
2 3
1 1
3
```

出力
```text
1
```

5 は 8 になり、後から入れた 1 が最小です。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline

heap = []
add = 0
for _ in range(int(input())):
    query = list(map(int, input().split()))
    if query[0] == 1:
        heappush(heap, query[1] - add)
    elif query[0] == 2:
        add += query[1]
    else:
        print(heappop(heap) + add)
```

計算量：O(Q log Q)

## 間違えやすいところ

- 入れるときに `add` を引き忘れると、入れる前の足し算まで受け取ってしまいます。

## 覚えておきたいこと

「全部に足す」は、**足した合計を1つの変数**で持つ。
