# ABC122 C - GeT AC

[問題ページ](https://atcoder.jp/contests/abc122/tasks/abc122_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：累積和**

## 問題の要約

A, C, G, T の文字列 S があります。「l 文字目から r 文字目までに `AC` は何回現れるか」に Q 回答えてください。

- N, Q ≤ 10^5

## 考え方

「先頭から i 文字目までに、`AC` が何回現れたか」を累積和で計算しておきます。`AC` は、**C の位置**で数えることにします。

l〜r 文字目の答えは、`count[r] − count[l]` です。

引くのが `count[l−1]` ではなく `count[l]` なのは、C が l 文字目にあるとき、相手の A が l−1 文字目で範囲の外になるため、数えてはいけないからです。

## 小さい例で確認

入力
```text
6 2
ACGACC
1 5
2 4
```

出力
```text
2
0
```

ACGAC には2回、CGA には0回です。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
S = input().strip()

count = [0] * (N + 1)
for i in range(1, N + 1):
    found = i >= 2 and S[i - 2:i] == "AC"  # i 文字目の C で終わる
    count[i] = count[i - 1] + found

for _ in range(Q):
    l, r = map(int, input().split())
    print(count[r] - count[l])
```

計算量：O(N + Q)

## 間違えやすいところ

- 毎回 `S[l:r].count("AC")` とすると、最大 10^10 回かかります。

## 覚えておきたいこと

2文字のものを累積和で数えるときは、**どちらの文字の位置で数えるか**を決める。
