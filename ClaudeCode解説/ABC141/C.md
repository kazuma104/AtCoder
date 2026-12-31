# ABC141 C - Attack Survival

[問題ページ](https://atcoder.jp/contests/abc141/tasks/abc141_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：正解数を数える**

## 問題の要約

N 人が K 点ずつ持っています。誰かが正解すると、その人以外が 1 点減ります。Q 回の正解の後、点が 1 以上の人を答えてください。

- N, Q ≤ 10^5

## 考え方

正解のたびに N−1 人の点を減らすと、間に合いません。

見方を変えて、「**全員が 1 点減り、正解した人だけ 1 点戻る**」と考えます。最後の点は、

```
K − Q + (自分が正解した回数)
```

です。

## 小さい例で確認

入力
```text
2 2 3
1
2
1
```

出力
```text
Yes
No
```

1の人は 2−3+2 = 1 点、2の人は 2−3+1 = 0 点です。

## コード

```python
import sys
input = sys.stdin.readline

N, K, Q = map(int, input().split())
correct = [0] * (N + 1)
for _ in range(Q):
    correct[int(input())] += 1
for i in range(1, N + 1):
    print("Yes" if K - Q + correct[i] > 0 else "No")
```

計算量：O(N + Q)

## 間違えやすいところ

- 0 点は敗退です。

## 覚えておきたいこと

「自分以外が減る」は、「**全員減って、自分だけ戻る**」。
