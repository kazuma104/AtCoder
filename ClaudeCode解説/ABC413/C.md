# ABC413 C - Large Queue

[問題ページ](https://atcoder.jp/contests/abc413/tasks/abc413_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「同じ数が何個」のまとまりで持つ**

## 問題の要約

空の列に、「最後に x を c 個加える」「先頭の k 個を取り除き、その合計を答える」を Q 回行ってください。

- Q ≤ 2×10^5、c, x, k ≤ 10^9

## 考え方

1個ずつ入れると、10^9 個になってしまいます。`(x, 残りの個数)` の**まとまり**で持ちます。

取り除くときは、先頭のまとまりから、

- 残りの個数が k 以下なら、まとまりを全部取り除き、k を減らす
- k より多ければ、必要な分だけ減らして終わり

1つのまとまりが全部なくなるのは1回だけなので、全体で O(Q) です。

## 小さい例で確認

入力
```text
5
1 2 3
1 4 5
2 3
1 6 2
2 5
```

出力
```text
11
19
```

最初は 3 + 3 + 5 = 11、次は 5 × 3 + 2 × 2 = 19 です。

## コード

```python
import sys
from collections import deque
input = sys.stdin.readline

queue = deque()
for _ in range(int(input())):
    q = list(map(int, input().split()))
    if q[0] == 1:
        queue.append([q[2], q[1]])
    else:
        k = q[1]
        total = 0
        while k > 0:
            first = queue[0]
            m = min(k, first[1])
            total += first[0] * m
            k -= m
            first[1] -= m
            if first[1] == 0:
                queue.popleft()
        print(total)
```

計算量：O(Q)

## 間違えやすいところ

- 入力の順番は「個数 c、数 x」です。

## 覚えておきたいこと

同じ物がたくさんあるときは、**「物と個数」のまとまり**で持つ。
