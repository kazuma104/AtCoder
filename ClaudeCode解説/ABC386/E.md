# ABC386 E - Maximize XOR

[問題ページ](https://atcoder.jp/contests/abc386/tasks/abc386_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：K が大きければ、選ばない方を選ぶ**

## 問題の要約

N 個の整数から K 個を選んで XOR を取ります。最大値を求めてください。

- N ≤ 2×10^5、選び方の数 C(N, K) ≤ 10^6

## 考え方

選び方は 100万通り以下なので、全部試せます。ただし、K が大きいと、1つの選び方につき K 回の計算が必要です。

XOR は、同じ数を2回取ると消えます。だから、「選んだ K 個の XOR」は「全部の XOR」と「**選ばない N − K 個**の XOR」の XOR です。

K が N の半分より大きいときは、選ばない N − K 個を選ぶことにします。すると、選ぶ個数は少なくなります。

選びながら XOR も計算していく深さ優先探索なら、むだなく全部試せます。

## 小さい例で確認

入力
```text
4 2
3 2 6 4
```

出力
```text
7
```

3 と 4 で 7 です。

## コード

```python
import sys
from functools import reduce
from operator import xor


def main():
    N, K = map(int, input().split())
    A = list(map(int, input().split()))
    base = 0
    if K > N - K:
        base = reduce(xor, A)
        K = N - K
    best = 0

    def dfs(start, rest, value):  # start 番目以降から、あと rest 個選ぶ
        nonlocal best
        if rest == 0:
            best = max(best, value)
        elif rest == 1:
            for i in range(start, N):
                x = value ^ A[i]
                if x > best:
                    best = x
        else:
            for i in range(start, N - rest + 1):
                dfs(i + 1, rest - 1, value ^ A[i])

    dfs(0, K, base)
    print(best)


main()
```

計算量：O(C(N, K))

## 間違えやすいところ

- N = K = 2×10^5 のとき、選び方は1通りでも、選ぶ個数が多いです。

## 覚えておきたいこと

XOR の選び方は、**選ばない方**で考えることもできる。個数が少ない方を選ぶ。
