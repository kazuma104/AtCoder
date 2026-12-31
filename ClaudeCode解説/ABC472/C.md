# ABC472 C - On a Diet

[問題ページ](https://atcoder.jp/contests/abc472/tasks/abc472_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：直近 M 日の合計を、1日ずつずらす**

## 問題の要約

N 日間、毎日おやつ（A_i カロリー）が出ます。「今日食べても、直近 M 日間（今日も入れる）に食べた合計が K 以下」なら食べます。毎日、食べるかどうかを答えてください。

- N ≤ 2×10^5

## 考え方

直近 M 日間に食べた合計を、`total` として持ちます。

日 i の初めに、範囲から外れる日 `i − M` に食べた分を引きます。それから、`total + A_i ≤ K` なら食べて、total に足します。

毎日の「食べた量」（食べなければ 0）を、リストに残しておけば、引くときに使えます。

## 小さい例で確認

入力
```text
4 2 5
3 3 2 5
```

出力
```text
Yes
No
Yes
No
```

3 日目は、2 日目に食べていないので 0 + 2 です。

## コード

```python
N, M, K = map(int, input().split())
A = list(map(int, input().split()))
eaten = [0] * N
total = 0
for i in range(N):
    if i >= M:
        total -= eaten[i - M]
    if total + A[i] <= K:
        eaten[i] = A[i]
        total += A[i]
        print("Yes")
    else:
        print("No")
```

計算量：O(N)

## 間違えやすいところ

- 引くのは、おやつのカロリーではなく、本当に食べた量です。

## 覚えておきたいこと

「直近 M 日」は、**1つ入れて、1つ出す**。
