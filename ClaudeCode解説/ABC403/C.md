# ABC403 C - 403 Forbidden

[問題ページ](https://atcoder.jp/contests/abc403/tasks/abc403_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部見られる人には印を付ける**

## 問題の要約

N 人のユーザと M 個のページがあります。「X に Y の権限を付ける」「X に全部のページの権限を付ける」「X が Y を見られるか答える」を Q 回行ってください。

- N, M, Q ≤ 2×10^5

## 考え方

「全部のページの権限」を、1つずつ集合に入れると、M × Q 回になってしまいます。

そこで、

- `all_ok[X]` = 全部見られるかどうかの**印**
- `pages` = (X, Y) の組の集合

の2つを持ちます。見られるのは、「印がある」か「組が集合にある」ときです。

## 小さい例で確認

入力
```text
2 3 5
1 1 2
3 1 1
3 1 2
2 2
3 2 3
```

出力
```text
No
Yes
Yes
```

ユーザ 1 はページ 2 だけ、ユーザ 2 は全部見られます。

## コード

```python
import sys
input = sys.stdin.readline

N, M, Q = map(int, input().split())
all_ok = [False] * (N + 1)
pages = set()
for _ in range(Q):
    q = tuple(map(int, input().split()))
    if q[0] == 1:
        pages.add(q[1:])
    elif q[0] == 2:
        all_ok[q[1]] = True
    else:
        print("Yes" if all_ok[q[1]] or q[1:] in pages else "No")
```

計算量：O(N + Q)

## 間違えやすいところ

- 「全部」を1つずつ書きこむと、間に合いません。

## 覚えておきたいこと

「全部に」という操作は、**印を1つ付けるだけ**にする。
