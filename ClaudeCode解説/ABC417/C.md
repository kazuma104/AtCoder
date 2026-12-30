# ABC417 C - Distance Indicators

[問題ページ](https://atcoder.jp/contests/abc417/tasks/abc417_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：式を移項して、i だけの値と j だけの値に分ける**

## 問題の要約

数列 A で、`i < j` かつ `j − i = A_i + A_j` となる組 (i, j) の個数を求めてください。

- N ≤ 2×10^5

## 考え方

式を、i だけの部分と j だけの部分に分けます。

```
j − A_j = i + A_i
```

j を左から順に見て、「今までに出てきた `i + A_i` の値ごとの個数」を持ちます。j ごとに、`j − A_j` と同じ値の個数を足せばよいです。

## 小さい例で確認

入力
```text
9
3 1 4 1 5 9 2 6 5
```

出力
```text
3
```

i + A_i は 4, 3, 7, 5, … です。j = 4 のとき 3、j = 7 のとき 5、j = 9 のとき 4 が見つかります。

## コード

```python
from collections import defaultdict

N = int(input())
A = list(map(int, input().split()))
count = defaultdict(int)
ans = 0
for j, a in enumerate(A):
    ans += count[j - a]
    count[j + a] += 1
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- A は正なので、`i + A_i = j − A_j` なら、必ず i < j です。

## 覚えておきたいこと

2つの番号の式は、**片方ずつに分けて**、同じ値を数える。
