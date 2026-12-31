# ABC128 D - equeue

[問題ページ](https://atcoder.jp/contests/abc128/tasks/abc128_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左右から取る個数を全部試す**

## 問題の要約

宝石が1列に並んだ筒から、左端か右端の宝石を取り出す、または手持ちの宝石を戻す操作を、合計 K 回まで行えます。手持ちの価値の合計の最大値を求めてください。

- N ≤ 50、K ≤ 100

## 考え方

先に取り出しを全部行い、後からいらない宝石を戻すと考えて構いません。

**左から a 個、右から b 個**取り出すことに決めます。`a + b ≤ N` かつ `a + b ≤ K` の組を、全部試します。

残りの操作回数は `K − a − b` 回です。この回数まで、手持ちの中で価値が**負のもの**を、小さい順に戻します。

全部の組の最大値が答えです。

## 小さい例で確認

入力
```text
4 3
-5 8 1 2
```

出力
```text
11
```

右から3個取ると 2+1+8 = 11 です。左から2個取って −5 を戻すと 8 なので、右から取る方が得です。

## コード

```python
N, K = map(int, input().split())
V = list(map(int, input().split()))

best = 0
limit = min(N, K)
for a in range(limit + 1):
    for b in range(limit - a + 1):
        have = sorted(V[:a] + V[N - b:])
        back = K - a - b  # 戻せる回数
        # 小さい方から back 個のうち、負のものは戻す
        value = sum(v for i, v in enumerate(have) if i >= back or v > 0)
        best = max(best, value)
print(best)
```

計算量：O(K² × K log K)

## 間違えやすいところ

- `V[-b:]` と書くと、b = 0 のとき全部になってしまいます。`V[N - b:]` とします。

## 覚えておきたいこと

操作の順番を整理して、**決めるべき数**（左右の個数）だけを試す。
