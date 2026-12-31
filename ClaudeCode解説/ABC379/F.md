# ABC379 F - Buildings 2

[問題ページ](https://atcoder.jp/contests/abc379/tasks/abc379_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：l から見えるもののうち、r より右のもの**

## 問題の要約

N 棟のビルが並んでいます。i < j で、間にビル j より高いビルがないとき、i から j が見えます。(l, r) ごとに、r より右のビルのうち、l と r の両方から見えるものの個数を答えてください。

- N, Q ≤ 2×10^5

## 考え方

ビル j（j > r）が l から見えるなら、l と j の間に j より高いビルはありません。r は l と j の間にいるので、r と j の間にもありません。だから、**l から見えれば、r からも必ず見えます**。

つまり、答えは「l から見えるビルのうち、番号が r より大きいものの個数」です。

l から見えるビルの一覧は、右から順に見ていくと、**スタック**で持てます（低いものを取り除きながら積む）。質問を l ごとにまとめておき、l まで来たときのスタックで、番号が r より大きいものの個数を**二分探索**で数えます。

スタックの中の番号は、下から順に小さくなっています。

## 小さい例で確認

入力
```text
5 3
2 1 4 3 5
1 2
3 5
1 4
```

出力
```text
2
0
1
```

1 から見えるのは 2, 3, 5 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    H = data[2:2 + N]
    queries = [[] for _ in range(N)]
    for q in range(Q):
        l, r = data[2 + N + 2 * q] - 1, data[3 + N + 2 * q] - 1
        queries[l].append((r, q))
    ans = [0] * Q
    stack = []
    for i in range(N - 1, -1, -1):
        for r, q in queries[i]:
            low, high = 0, len(stack)  # stack[low-1] > r、stack[high] <= r
            while low < high:
                m = (low + high) // 2
                if stack[m] > r:
                    low = m + 1
                else:
                    high = m
            ans[q] = low
        while stack and H[stack[-1]] < H[i]:
            stack.pop()
        stack.append(i)
    print("\n".join(map(str, ans)))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- ビル r も、l から見えるビルに入りますが、「r より右」だけを数えます。

## 覚えておきたいこと

2つの条件があるときは、**片方がもう片方を含んでいないか**を考える。
