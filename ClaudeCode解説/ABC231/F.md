# ABC231 F - Jealous Two

[問題ページ](https://atcoder.jp/contests/abc231/tasks/abc231_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替えとBIT**

## 問題の要約

プレゼントが N 種類あり、嬉しさは高橋君が A_i、青木君が B_i です。高橋君に i、青木君に j を渡します（同じ種類でもよい）。`A_i ≥ A_j` かつ `B_j ≥ B_i` となる組は何通りですか。

- N ≤ 2×10^5

## 考え方

条件が2つあるので、1つは**並べ替え**、もう1つは **BIT** で処理します。

A の小さい順に並べると、「A_j ≤ A_i」となる j は、i と同じか前にあるものです。そこで、A の順に見ながら、「今までの j の中で、B_j が B_i 以上のもの」を BIT で数えます。

A が同じもの同士は、お互いに数えなければなりません。**同じ A のグループを全部 BIT に入れてから**、そのグループの答えを数えます。

B の値は大きいので、座標圧縮しておきます。

## 小さい例で確認

入力
```text
3
1 2 3
10 1 1
```

出力
```text
6
```

自分同士の3通りと、(2,1), (3,1), (3,2) の3通りです。

## コード

```python
from itertools import groupby

N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
rank = {b: i for i, b in enumerate(sorted(set(B), reverse=True), 1)}  # 大きい順

tree = [0] * (len(rank) + 1)
ans = 0
for _, group in groupby(sorted(zip(A, B)), key=lambda x: x[0]):
    group = [rank[b] for _, b in group]
    for x in group:  # 先に全部入れる
        while x < len(tree):
            tree[x] += 1
            x += x & -x
    for x in group:  # B が同じか大きいものを数える
        while x > 0:
            ans += tree[x]
            x -= x & -x
print(ans)
```

計算量：O(N log N)

## 間違えやすいところ

- 同じプレゼントを2人に渡す場合（i = j）も数えます。

## 覚えておきたいこと

2つの大小の条件は、**1つを並べ替え、もう1つを BIT**。
