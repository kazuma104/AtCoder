# ABC328 C - Consecutive

[問題ページ](https://atcoder.jp/contests/abc328/tasks/abc328_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：隣と同じ場所の累積和**

## 問題の要約

文字列 S と Q 個の質問 (l, r) があります。l〜r 文字目の中で、同じ文字が隣り合う場所は何か所ですか。

- N, Q ≤ 3×10^5

## 考え方

場所 p（p 文字目と p+1 文字目）が同じ文字なら 1、違えば 0 という列を作り、その**累積和**を計算しておきます。

`total[p]` = 1〜p の場所のうち、隣と同じものの個数、とすると、質問の答えは、

```
total[r − 1] − total[l − 1]
```

です。

## 小さい例で確認

入力
```text
5 3
aabbb
1 5
2 3
3 5
```

出力
```text
3
0
2
```

同じ場所は 1, 3, 4 です。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
S = input().strip()
total = [0] * (N + 1)
for p in range(1, N):
    total[p] = total[p - 1] + (S[p - 1] == S[p])
out = []
for _ in range(Q):
    l, r = map(int, input().split())
    out.append(total[r - 1] - total[l - 1])
print("\n".join(map(str, out)))
```

計算量：O(N + Q)

## 間違えやすいところ

- 場所 r（r と r+1 文字目）は、範囲からはみ出すので数えません。

## 覚えておきたいこと

区間の個数の質問は、**累積和**を先に作る。
