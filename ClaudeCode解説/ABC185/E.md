# ABC185 E - Sequence Matching

[問題ページ](https://atcoder.jp/contests/abc185/tasks/abc185_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：編集距離**

## 問題の要約

2つの数列から要素をいくつか取り除いて、同じ長さにします。「取り除いた数 + 残した列で値が違う場所の数」の最小値を求めてください。

- N, M ≤ 1000

## 考え方

`dp[i][j]` = A の前から i 個、B の前から j 個を処理したときの最小、とします。

最後にした操作は、次の3つのどれかです。

- A の i 番目を取り除く → `dp[i−1][j] + 1`
- B の j 番目を取り除く → `dp[i][j−1] + 1`
- A の i 番目と B の j 番目を組にする → `dp[i−1][j−1] +（違えば 1）`

これは、文字列の「編集距離」と同じ計算です。

## 小さい例で確認

入力
```text
3 2
1 2 3
1 3
```

出力
```text
1
```

A の 2 を取り除くと同じになります。

## コード

```python
N, M = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

dp = list(range(M + 1))  # A が 0 個のとき
for i in range(1, N + 1):
    new = [i]
    for j in range(1, M + 1):
        same = dp[j - 1] + (A[i - 1] != B[j - 1])
        new.append(min(dp[j] + 1, new[j - 1] + 1, same))
    dp = new
print(dp[M])
```

計算量：O(NM)

## 間違えやすいところ

- 片方が 0 個のときは、もう片方を全部取り除くので、個数がそのまま値になります。

## 覚えておきたいこと

2つの列をくらべる問題は、**前から何個ずつ見たか**を状態にする。
