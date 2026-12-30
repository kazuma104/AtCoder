# ABC354 F - Useless for LIS

[問題ページ](https://atcoder.jp/contests/abc354/tasks/abc354_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左からの長さと右からの長さを足す**

## 問題の要約

数列 A の最長増加部分列（どんどん大きくなる、一番長い部分列）に、A_t が使われることがあるような t を、全部答えてください（テストケースは T 個、N の合計は 2×10^5 以下）。

## 考え方

t ごとに、

- `left[t]` = t で終わる増加部分列の、最大の長さ
- `right[t]` = t から始まる増加部分列の、最大の長さ

を求めます。t を通る一番長い増加部分列の長さは `left[t] + right[t] − 1` なので、これが全体の最大 L と等しければ、t は使われることがあります。

left は、最長増加部分列のいつもの方法（二分探索）で求まります。`tails[k]` = 長さ k+1 の増加部分列の、最後の値の最小、とすると、`bisect_left(tails, a)` の場所が、a を入れる場所です。

right は、列を逆から見て、値の符号を逆にすれば、同じ関数で求まります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1
5
2 1 4 5 3
```

出力
```text
4
1 2 3 4
```

2, 4, 5 と 1, 4, 5 の長さが3です。

## コード

```python
import sys
from bisect import bisect_left
input = sys.stdin.readline


def lengths(A):
    tails = []
    result = []
    for a in A:
        k = bisect_left(tails, a)
        if k == len(tails):
            tails.append(a)
        else:
            tails[k] = a
        result.append(k + 1)
    return result


for _ in range(int(input())):
    N = int(input())
    A = list(map(int, input().split()))
    left = lengths(A)
    right = lengths([-a for a in reversed(A)])[::-1]
    L = max(left)
    ans = [t + 1 for t in range(N) if left[t] + right[t] - 1 == L]
    print(len(ans))
    print(*ans)
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ値は続けて使えないので、`bisect_left` を使います。

## 覚えておきたいこと

「最適な答えに使われるか」は、**左からの最大 + 右からの最大**が、全体の最大と同じかで分かる。
