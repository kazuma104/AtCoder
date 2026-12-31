# ABC446 C - Omelette Restaurant

[問題ページ](https://atcoder.jp/contests/abc446/tasks/abc446_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：古い順の列から取り出す**

## 問題の要約

N 日間、毎朝 A_i 個の卵を仕入れ、昼に B_i 個を古い順に使い、夜に、仕入れてから D 日以上たった卵を捨てます。最後に残る卵の個数を求めてください（N の合計は 2×10^5 以下）。

## 考え方

卵を `(仕入れた日, 個数)` のまとまりとして、仕入れた順に**列（キュー）**に並べます。

毎日、

1. 朝：最後に `(i, A_i)` を加える
2. 昼：先頭から、合計 B_i 個を取り除く
3. 夜：先頭の仕入れた日が `i − D` 以前なら捨てる

まとまりは1日に1つ増えるだけなので、取り除く回数も全部で N 回くらいです。

## 小さい例で確認

入力
```text
1
4 2
3 4 2 5
1 2 3 1
```

出力
```text
7
```

2 日目の夜に、1日目の残りはもうありません。2日目の残りは 4 日目の昼に使い切り、3日目の 2 個と 4 日目の 5 個が残ります。

## コード

```python
import sys
from collections import deque


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N, D = data[p], data[p + 1]
        A = data[p + 2:p + 2 + N]
        B = data[p + 2 + N:p + 2 + 2 * N]
        p += 2 + 2 * N
        eggs = deque()
        for i in range(N):
            eggs.append([i, A[i]])
            use = B[i]
            while use > 0:
                k = min(use, eggs[0][1])
                use -= k
                eggs[0][1] -= k
                if eggs[0][1] == 0:
                    eggs.popleft()
            while eggs and eggs[0][0] <= i - D:
                eggs.popleft()
        print(sum(c for d, c in eggs))


main()
```

計算量：O(N)

## 間違えやすいところ

- 使うのが先で、捨てるのは後です。

## 覚えておきたいこと

「古い順に使う」は、**キュー**に、まとまりで入れる。
