# ABC448 D - Integer-duplicated Path

[問題ページ](https://atcoder.jp/contests/abc448/tasks/abc448_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：入るときに数え、出るときにもどす**

## 問題の要約

木の頂点に整数が書かれています。頂点 1 から頂点 k までの道の中に、同じ整数の頂点が2つ以上あるかどうかを、全部の k について答えてください。

- N ≤ 2×10^5

## 考え方

頂点 1 から**深さ優先探索**をして、「今いる頂点までの道にある整数」の集合を持ちます。

頂点 v に入るとき、

- 親の答えが Yes なら、v も Yes
- A_v がもう集合にあれば、Yes
- なければ、集合に加える（出るときに消す）

出るときに、**自分が加えたものだけ**を消すのが大切です。再帰を使わず、「出る」しるしをスタックに積んでおきます。

## 小さい例で確認

入力
```text
5
1 2 1 3 2
1 2
2 3
1 4
4 5
```

出力
```text
No
No
Yes
No
No
```

1 → 2 → 3 の道だけ、1 が 2 回出てきます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[:N + 1]
    graph = [[] for _ in range(N + 1)]
    for i in range(N + 1, 3 * N - 1, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    ans = [None] * (N + 1)
    ans[0] = False
    on_path = set()
    stack = [(1, 0)]
    while stack:
        v, parent = stack.pop()
        if v < 0:  # 頂点 -v から出る
            on_path.discard(A[-v])
            continue
        if ans[parent] or A[v] in on_path:
            ans[v] = True
        else:
            ans[v] = False
            on_path.add(A[v])
            stack.append((-v, 0))
        for u in graph[v]:
            if u != parent:
                stack.append((u, v))
    print("\n".join(["Yes" if x else "No" for x in ans[1:]]))


main()
```

計算量：O(N)

## 間違えやすいところ

- 同じ整数がもうあったときに、出るときに消してしまうと、上の頂点の分まで消えてしまいます。

## 覚えておきたいこと

根からの道の情報は、深さ優先探索で**入るときに加え、出るときにもどす**。
