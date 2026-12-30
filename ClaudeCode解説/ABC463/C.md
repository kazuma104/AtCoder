# ABC463 C - Tallest at the Moment

[問題ページ](https://atcoder.jp/contests/abc463/tasks/abc463_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：去る時刻の順なら、残りはいつも後ろの部分**

## 問題の要約

会議室に N 人がいて、人 i の身長は H_i、L_i 分後に去ります（L は小さい順）。Q 個のクエリごとに、`T + 0.5` 分後に残っている人の、身長の最大を答えてください。

- N, Q ≤ 3×10^5

## 考え方

残っているのは、`L_i > T` の人です。L は小さい順に並んでいるので、残っている人は、いつも**列の後ろの部分**です。

だから、「i 番目から最後までの身長の最大」を、後ろから順に計算しておきます。クエリでは、`L_i > T` となる最初の i を**二分探索**で見つけて、その値を答えます。

## 小さい例で確認

入力
```text
3
5 2
9 3
4 8
3
0 2 3
```

出力
```text
9
9
4
```

T = 3 のとき、2 人目はもう去っています。

## コード

```python
import sys
from bisect import bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    H, L = data[1:2 * N + 1:2], data[2:2 * N + 1:2]
    for i in range(N - 2, -1, -1):
        H[i] = max(H[i], H[i + 1])
    print("\n".join([str(H[bisect_right(L, t)]) for t in data[2 * N + 2:]]))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- ちょうど T 分後に去る人は、`T + 0.5` 分後にはもういません。

## 覚えておきたいこと

条件に合うものが「後ろの部分」になるなら、**後ろからの最大** + 二分探索。
