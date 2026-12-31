# ABC262 C - Min Max Pair

[問題ページ](https://atcoder.jp/contests/abc262/tasks/abc262_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2つの場合に分ける**

## 問題の要約

長さ N の数列 a について、`i < j`、`min(a_i, a_j) = i`、`max(a_i, a_j) = j` を満たす組 (i, j) の個数を求めてください。

- N ≤ 5×10^5

## 考え方

条件を満たすのは、次の2つの場合だけです。

1. `a_i = i` かつ `a_j = j` … そのままの場所にある2つ
2. `a_i = j` かつ `a_j = i` … お互いを指している2つ

1 は、`a_i = i` となる i の個数を k とすると、`k(k − 1) ÷ 2` 通りです。

2 は、`a_i > i` で `a[a_i] = i` となる i を数えます。

## 小さい例で確認

入力
```text
4
1 3 2 4
```

出力
```text
2
```

(1,4) と (2,3) です。

## コード

```python
N = int(input())
a = [0] + list(map(int, input().split()))
k = 0
ans = 0
for i in range(1, N + 1):
    if a[i] == i:
        k += 1
    elif a[i] > i and a[a[i]] == i:
        ans += 1
print(ans + k * (k - 1) // 2)
```

計算量：O(N)

## 間違えやすいところ

- 2 の組を2回数えないように、`a_i > i` のときだけ数えます。

## 覚えておきたいこと

min と max の条件は、**どちらがどちらか**で場合分けする。
