# ABC283 B - First Query Problem

[問題ページ](https://atcoder.jp/contests/abc283/tasks/abc283_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：命令ごとに分ける**

## 問題の要約

長さ N の列に、Q 個の命令を行います。`1 k x` は A_k を x に変える、`2 k` は A_k を出力する、です。

- N, Q ≤ 10^5

## 考え方

命令の先頭の数で場合を分けます。どちらもリストの 1 か所を見るだけなので、すぐに終わります。

## 小さい例で確認

入力
```text
3
1 3 5
4
2 2
1 2 0
2 2
2 3
```

出力
```text
3
0
5
```

2 番目が 3 から 0 に変わります。

## コード

```python
import sys

input = sys.stdin.readline
N = int(input())
A = [0] + input().split()
for _ in range(int(input())):
    q = input().split()
    k = int(q[1])
    if q[0] == "1":
        A[k] = q[2]
    else:
        print(A[k])
```

計算量：O(N + Q)

## 間違えやすいところ

- 命令によって数の個数が違うので、行ごと読んでから分けます。

## 覚えておきたいこと

命令の問題は、**先頭の数で分ける**。
