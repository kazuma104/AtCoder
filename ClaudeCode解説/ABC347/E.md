# ABC347 E - Set Add Query

[問題ページ](https://atcoder.jp/contests/abc347/tasks/abc347_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：集合の大きさの累積和の、差を足す**

## 問題の要約

数列 A（最初は全部 0）と集合 S（最初は空）があります。Q 回、「x が S にあれば消し、なければ入れる。その後、S に入っている全部の j について、A_j に |S| を足す」を行います。最後の A を答えてください。

- N, Q ≤ 2×10^5

## 考え方

j が集合に入っている間、A_j には、毎回そのときの |S| が足されます。

`total[i]` = 1〜i 回目の |S| の合計（累積和）とします。j が p 回目に入り、q 回目に消されたなら、p 〜 q−1 回目の |S| が足されるので、

```
total[q − 1] − total[p − 1]
```

だけ増えます。

だから、「入ったとき」に、その直前の total を覚えておき、「消えたとき」に差を足せばよいです。最後まで残っているものは、最後の total との差を足します。

## 小さい例で確認

入力
```text
3 4
1 3 3 2
```

出力
```text
6 2 2
```

|S| は 1, 2, 1, 2 です。1 はずっと入っているので 6 です。

## コード

```python
N, Q = map(int, input().split())
X = list(map(int, input().split()))
A = [0] * (N + 1)
start = [-1] * (N + 1)  # 入ったときの、直前の合計（-1 は入っていない）
size = 0
total = 0
for x in X:
    if start[x] >= 0:
        A[x] += total - start[x]
        start[x] = -1
        size -= 1
    else:
        start[x] = total
        size += 1
    total += size
for j in range(1, N + 1):
    if start[j] >= 0:
        A[j] += total - start[j]
print(*A[1:])
```

計算量：O(N + Q)

## 間違えやすいところ

- 毎回、集合の全部の要素に足すと、O(NQ) になります。

## 覚えておきたいこと

「入っている間ずっと足される」ものは、**入ったときと出たときの累積和の差**。
