# ABC407 F - Sums of Sliding Window Maximum

[問題ページ](https://atcoder.jp/contests/abc407/tasks/abc407_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：数ごとに、最大になる区間の個数を長さ別に足す**

## 問題の要約

数列 A について、長さ k の連続する部分全部の「最大値」の合計を、k = 1〜N のそれぞれについて求めてください。

- N ≤ 2×10^5

## 考え方

A_i が最大になる区間を考えます。左へは、A_i 以上の数にぶつかるまで a 通り（自分を含む）、右へは、A_i より大きい数にぶつかるまで b 通りのばせるとします（片方だけ「以上」にして、同じ値を2回数えないようにする）。**スタック**で全部の i の a, b が求まります。

### 長さごとの個数

A_i を含み、その範囲に収まる長さ k の区間の個数は、k を増やすと、

- 最初は 1, 2, 3, … と増える（`min(a, b)` まで）
- しばらく同じ（`max(a, b)` まで）
- 1 ずつ減って、`k = a + b` で 0 になる

という**台形**です。

### 台形をまとめて足す

台形の「傾きが変わる場所」は4か所だけです。そこに ±A_i を書いておき、最後に累積和を**2回**取れば、全部の台形の合計になります（**いもす法**を2回）。

- `k = 1` に +A_i
- `k = min(a, b) + 1` に −A_i
- `k = max(a, b) + 1` に −A_i
- `k = a + b + 1` に +A_i

## 小さい例で確認

入力
```text
4
5 3 4 2
```

出力
```text
14
13
9
5
```

k = 2 では 5 + 4 + 4 = 13 です。

## コード

```python
from itertools import accumulate

N = int(input())
A = list(map(int, input().split()))
left = [-1] * N  # 左で、A[i] 以上の一番近い場所
right = [N] * N  # 右で、A[i] より大きい一番近い場所
stack = []
for i in range(N):
    while stack and A[stack[-1]] < A[i]:
        right[stack.pop()] = i
    if stack:
        left[i] = stack[-1]
    stack.append(i)
change = [0] * (N + 3)
for i in range(N):
    a, b = i - left[i], right[i] - i
    change[1] += A[i]
    change[min(a, b) + 1] -= A[i]
    change[max(a, b) + 1] -= A[i]
    change[a + b + 1] += A[i]
ans = list(accumulate(accumulate(change)))
print("\n".join(map(str, ans[1:N + 1])))
```

計算量：O(N)

## 間違えやすいところ

- 左右とも「以上」にすると、同じ値が並んだとき、数え落とします。

## 覚えておきたいこと

「区間の最大の合計」は、**どの数が最大になるか**で分ける。台形は、傾きの変化を書いて累積和を2回。
