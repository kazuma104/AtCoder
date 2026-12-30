# ABC438 D - Tail of Snake

[問題ページ](https://atcoder.jp/contests/abc438/tasks/abc438_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：頭、胴、尾のどこにいるかの DP**

## 問題の要約

数列 A, B, C があります。1 ≤ x < y < N を選び、`A の 1〜x` + `B の x+1〜y` + `C の y+1〜N` の合計を最大にしてください。

- N ≤ 3×10^5

## 考え方

左から順に、それぞれのブロックを「頭（A）」「胴（B）」「尾（C）」に決めます。順番は必ず 頭 → 胴 → 尾 で、どれも1つ以上必要です。

今のブロックがどれかで分けて、合計の最大を持ちます。

- `a` = 今が頭：ずっと頭
- `b` = 今が胴：前が頭か胴
- `c` = 今が尾：前が胴か尾

```
c = max(b, c) + C_i、  b = max(a, b) + B_i、  a = a + A_i
```

（前の値を使うので、c, b, a の順に更新します。）

最後が尾の `c` が答えです。

## 小さい例で確認

入力
```text
4
5 1 1 1
1 4 2 1
1 1 3 6
```

出力
```text
18
```

頭 5、胴 4、尾 3 + 6 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
C = list(map(int, input().split()))
LOW = -(10**18)
a, b, c = 0, LOW, LOW
for i in range(N):
    c = max(b, c) + C[i]
    b = max(a, b) + B[i] if i > 0 else LOW  # 最初のブロックは必ず頭
    a += A[i]
print(c)
```

計算量：O(N)

## 間違えやすいところ

- 頭、胴、尾のどれも、空にはできません。

## 覚えておきたいこと

「順に区切る」問題は、**今どの部分にいるか**を状態にした DP。
