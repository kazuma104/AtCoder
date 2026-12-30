# ABC448 C - Except and Min

[問題ページ](https://atcoder.jp/contests/abc448/tasks/abc448_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい方から6個だけ覚えておく**

## 問題の要約

N 個のボールに数 A_i が書かれています。クエリごとに、K 個（5個以下）のボールを取り除いたときの、残りの最小値を答えてください（ボールは後でもどす）。

- N ≤ 3×10^5、Q ≤ 2×10^5

## 考え方

取り除くのは最大 5 個です。だから、小さい方から **6 個**のボールを覚えておけば、そのうちの少なくとも1つは必ず残ります。

クエリごとに、小さい順に見て、取り除かれていない最初のものを答えます。

## 小さい例で確認

入力
```text
6 2
3 1 4 1 5 9
2 2 4
1 1
```

出力
```text
3
1
```

1つ目は、1 が2つともなくなって 3 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[1:2 + N]  # A[1] 〜 A[N]
    small = sorted(range(1, N + 1), key=A.__getitem__)[:6]
    p = 2 + N
    out = []
    for _ in range(Q):
        k = data[p]
        removed = data[p + 1:p + 1 + k]
        p += 1 + k
        for i in small:
            if i not in removed:
                out.append(A[i])
                break
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log N + Q)

## 間違えやすいところ

- 値ではなく、**番号**で取り除かれたかを調べます（同じ値のボールがあるため）。

## 覚えておきたいこと

「最大 k 個を除いた最小」は、**小さい方から k + 1 個**だけ見ればよい。
