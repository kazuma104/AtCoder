# ABC267 C - Index × A(Continuous ver.)

[問題ページ](https://atcoder.jp/contests/abc267/tasks/abc267_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つずらしたときの変化だけ計算する**

## 問題の要約

数列 A の長さ M の連続した部分 B について、`1×B_1 + 2×B_2 + … + M×B_M` の最大値を求めてください。

- N ≤ 2×10^5

## 考え方

毎回全部計算すると、N×M 回になります。1つ右へずらしたときの変化を考えます。

- 今の部分の普通の合計を `total`、答えの式の値を `score` とする
- 右へ1つずらすと、残る数の係数は、全部 1 ずつ減る。最初の数も係数 1 → 0 になるので、合わせて `score − total` になる
- 新しい数 x が、係数 M で入る：`+ M × x`

その後、`total` も「新しい数を足し、抜けた数を引く」と更新します。

## 小さい例で確認

入力
```text
4 2
5 4 -1 8
```

出力
```text
15
```

−1×1 + 8×2 = 15 です。

## コード

```python
N, M = map(int, input().split())
A = list(map(int, input().split()))
total = sum(A[:M])
score = sum((i + 1) * A[i] for i in range(M))
best = score
for i in range(M, N):
    score += M * A[i] - total
    total += A[i] - A[i - M]
    best = max(best, score)
print(best)
```

計算量：O(N)

## 間違えやすいところ

- total を更新する前に、score を更新します。順番を逆にすると違う値になります。
- 答えはマイナスのこともあります。

## 覚えておきたいこと

ずらしていく計算は、**変わった分だけ**を足し引きする。
