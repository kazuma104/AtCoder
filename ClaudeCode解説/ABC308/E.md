# ABC308 E - MEX

[問題ページ](https://atcoder.jp/contests/abc308/tasks/abc308_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中の E を決めて数える**

## 問題の要約

0, 1, 2 の数列 A と、M, E, X の文字列 S があります。`S_i S_j S_k = MEX`（i < j < k）となる全部の組について、`mex(A_i, A_j, A_k)`（入っていない最小の 0 以上の整数）を合計してください。

- N ≤ 2×10^5

## 考え方

**真ん中の E** の場所 j を決めます。

- 左にある M のうち、A が 0, 1, 2 のものの個数 `left[0], left[1], left[2]`
- 右にある X のうち、A が 0, 1, 2 のものの個数 `right[…]`

が分かれば、`3 × 3` = 9通りの組について、

```
left[a] × right[b] × mex(a, A_j, b)
```

を足せばよいです。

前から順に見て、M が来たら left を増やし、X が来たら right を減らしていけば、個数はすぐに分かります。

## 小さい例で確認

入力
```text
4
1 1 0 2
MEEX
```

出力
```text
3
```

(1,1,2) の mex は 0、(1,0,2) の mex は 3 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
S = input()


def mex(*values):
    m = 0
    while m in values:
        m += 1
    return m


table = [[[mex(a, e, b) for b in range(3)] for e in range(3)] for a in range(3)]
left = [0] * 3
right = [0] * 3
for a, c in zip(A, S):
    if c == "X":
        right[a] += 1
ans = 0
for e, c in zip(A, S):
    if c == "M":
        left[e] += 1
    elif c == "X":
        right[e] -= 1
    else:
        for a in range(3):
            for b in range(3):
                ans += left[a] * right[b] * table[a][e][b]
print(ans)
```

計算量：O(9N)

## 間違えやすいところ

- mex は 0〜3 の値になります（0, 1, 2 が全部あれば 3）。

## 覚えておきたいこと

3つの組を数えるときは、**真ん中を決めて、左右の個数**を掛ける。
