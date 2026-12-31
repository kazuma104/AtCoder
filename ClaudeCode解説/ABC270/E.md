# ABC270 E - Apple Baskets on Circle

[問題ページ](https://atcoder.jp/contests/abc270/tasks/abc270_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：何周できるかを二分探索**

## 問題の要約

N 個のかごが円に並び、かご i にりんごが A_i 個あります。かご 1 から順に、あれば1個食べて右へ進むことを繰り返します。ちょうど K 個食べたときの、それぞれのかごの残りを答えてください。

- N ≤ 10^5、A_i, K ≤ 10^12

## 考え方

ちょうど t 周したとき、かご i からは `min(A_i, t)` 個食べています。合計は `Σ min(A_i, t)` で、t を大きくすると増えます。

そこで、合計が K **以下**になる最大の t を、**二分探索**で求めます。

残りは `K − Σ min(A_i, t)` 個で、これはあと1周の中で終わります。t 周した後の残りがあるかごから、順に1個ずつ食べます。

## 小さい例で確認

入力
```text
4 7
3 1 0 5
```

出力
```text
0 0 0 2
```

2周で 2+1+0+2 = 5 個、残り2個を1番と4番から食べます。

## コード

```python
N, K = map(int, input().split())
A = list(map(int, input().split()))
low, high = 0, 10**12 + 1  # low 周はできる、high 周はできない（か、全部なくなる）
while high - low > 1:
    t = (low + high) // 2
    if sum(min(a, t) for a in A) <= K:
        low = t
    else:
        high = t
rest = K - sum(min(a, low) for a in A)
A = [a - min(a, low) for a in A]
for i in range(N):
    if rest > 0 and A[i] > 0:
        A[i] -= 1
        rest -= 1
print(*A)
```

計算量：O(N log(最大値))

## 間違えやすいところ

- 1周ずつ動かすと、最大で 10^12 周になります。

## 覚えておきたいこと

「何周できるか」は、**食べた合計が増える一方**なので二分探索。
