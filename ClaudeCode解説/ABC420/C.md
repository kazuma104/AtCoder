# ABC420 C - Sum of Min Query

[問題ページ](https://atcoder.jp/contests/abc420/tasks/abc420_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：変わった場所の分だけ直す**

## 問題の要約

数列 A, B があります。1か所の値を変えるたびに、`Σ min(A_k, B_k)` を答えてください。

- N, Q ≤ 2×10^5

## 考え方

毎回、全部を足し直すと `N × Q` 回になります。

合計を1つ持っておき、場所 X が変わるときは、

1. 変わる前の `min(A_X, B_X)` を引く
2. 値を変える
3. 変わった後の `min(A_X, B_X)` を足す

とすれば、1回 O(1) です。

## 小さい例で確認

入力
```text
4 3
3 1 4 1
2 7 1 8
A 2 3
B 3 3
A 1 7
```

出力
```text
7
9
9
```

最初の合計は 2 + 1 + 1 + 1 = 5、A_2 を 3 にすると 7 です。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
total = sum(map(min, A, B))
for _ in range(Q):
    c, x, v = input().split()
    x = int(x) - 1
    total -= min(A[x], B[x])
    if c == "A":
        A[x] = int(v)
    else:
        B[x] = int(v)
    total += min(A[x], B[x])
    print(total)
```

計算量：O(N + Q)

## 間違えやすいところ

- 値を変える前に、引いておきます。

## 覚えておきたいこと

1か所の変更は、**前の分を引いて、後の分を足す**。
