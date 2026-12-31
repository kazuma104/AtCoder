# ABC159 D - Banned K

[問題ページ](https://atcoder.jp/contests/abc159/tasks/abc159_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つ除いた影響だけ計算する**

## 問題の要約

数の書かれた N 個のボールがあります。それぞれの k について、k 番目を除いたとき、同じ数のボール2個を選ぶ方法の数を答えてください。

- N ≤ 2×10^5

## 考え方

まず、除かないときの全体の数を求めます。数 v が c 個あれば、`c(c−1)÷2` 通りです。これを合計します。

k 番目を除くと、減るのは「k 番目のボールを使う選び方」だけです。同じ数のボールは自分以外に `c − 1` 個あるので、`c − 1` 通り減ります。

## 小さい例で確認

入力
```text
3
1 1 2
```

出力
```text
0
0
1
```

全体は1通り。1 を除くと 1 減って 0、2 を除いても 1 のままです。

## コード

```python
from collections import Counter

N = int(input())
A = list(map(int, input().split()))
count = Counter(A)
total = sum(c * (c - 1) // 2 for c in count.values())
for a in A:
    print(total - (count[a] - 1))
```

計算量：O(N)

## 間違えやすいところ

- k ごとに最初から数えると O(N²) です。

## 覚えておきたいこと

「1つ除いた答え」は、**全体から、減る分だけ引く**。
