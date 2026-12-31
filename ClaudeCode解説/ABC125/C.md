# ABC125 C - GCD on Blackboard

[問題ページ](https://atcoder.jp/contests/abc125/tasks/abc125_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前後からの累積**

## 問題の要約

N 個の数のうち1つを、好きな数に書き換えられます。全部の最大公約数の最大値を求めてください。

- N ≤ 10^5

## 考え方

1つを自由に書き換えられるので、その数を「残りの最大公約数」と同じにすれば、最大公約数は変わりません。つまり、**1つを除いた、残りの最大公約数**を最大にすればよいのです。

除く場所は N 通りあります。毎回計算し直すと O(N²) なので、

- `left[i]`：先頭から i 個の最大公約数
- `right[i]`：i 番目から最後までの最大公約数

を先に計算しておきます。i 番目を除いた最大公約数は `gcd(left[i], right[i+1])` です。

## 小さい例で確認

入力
```text
3
12 9 6
```

出力
```text
6
```

9 を除くと、12 と 6 の最大公約数は 6 です。

## コード

```python
from math import gcd

N = int(input())
A = list(map(int, input().split()))

left = [0] * (N + 1)
right = [0] * (N + 1)
for i in range(N):
    left[i + 1] = gcd(left[i], A[i])
for i in range(N - 1, -1, -1):
    right[i] = gcd(right[i + 1], A[i])
print(max(gcd(left[i], right[i + 1]) for i in range(N)))
```

計算量：O(N log(最大))

## 間違えやすいところ

- 最大公約数は、足し算と違って「引く」ことができません。だから前後の両方から計算します。

## 覚えておきたいこと

「1つだけ除く」は、**前からと後ろからの累積**を組み合わせる。
