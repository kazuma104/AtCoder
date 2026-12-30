# ABC311 Ex - Many Illumination Plans

[問題ページ](https://atcoder.jp/contests/abc311/tasks/abc311_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重い子から先に計算して、使い回す**

## 問題の要約

頂点に美しさ・重さ・色（2色）のある木があります。頂点 v の部分木から、v 以外の頂点をいくつか取り除き（子は親につなぎ直す）、「親子の色が全部違う」「重さの合計が X 以下」にします。美しさの合計の最大値を、全部の v について求めてください。

- N ≤ 200、X ≤ 50000

## 考え方

### 残した頂点の条件

残した頂点から見て、「残っている一番近い先祖」の色が違えばよいです。だから、部分木ごとに、「一番上に残る頂点の色が全部 c」という場合を考えます（c = 0, 1）。

### ナップサックを順に渡す

`dp[w]` = 重さ w 以下での、美しさの最大とします。2つの dp を合わせる計算は `X²` で重いので、代わりに、**dp を部分木に渡して、頂点を1つずつ加えてもらう**方法を使います。

`f(v, dp)` = 「dp に、v の部分木から選んだものを加えた結果」を、上の色が 0 の場合と 1 の場合の2つ返す、とします。

- v を残さない：上の色が c → 子の部分木も、上の色が c
- v を残す（v の色が c のとき）：子の部分木は、上の色が `1 − c`。その後 v を加える

子が何個もあるとき、色 0 用と 1 用の2つの dp を順に渡していきます。

### 重い子を先に

最初の子には、同じ dp を渡すので、1回呼ぶだけで両方の結果が得られます。2番目からの子は、dp が2つに分かれているので、**2回**呼ぶ必要があります。

そこで、一番大きい部分木（重い子）を最初にします。すると、頂点を加える回数は、全体で約 `N^1.59` = 4500 回で済みます。

### 全部の v の答え

重い子は最初の空の dp を受け取るので、根から計算したときに、「重い子をたどる道」の頂点の答えも一緒に求まります。それ以外の頂点からは、改めて計算を始めます。

## 小さい例で確認

入力
```text
3 10
1 1
10 5 0
20 5 1
30 9 0
```

出力
```text
30
20
30
```

頂点1と頂点2を残すと、重さ 10、美しさ 30 です。

## コード

```python
import sys
import numpy as np
sys.setrecursionlimit(10000)


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, X = data[0], data[1]
    children = [[] for _ in range(N + 1)]
    for i in range(2, N + 1):
        children[data[i]].append(i)
    pos = N + 1
    beauty, weight, color = [0], [0], [0]
    for i in range(N):
        beauty.append(data[pos + 3 * i])
        weight.append(data[pos + 3 * i + 1])
        color.append(data[pos + 3 * i + 2])
    size = [1] * (N + 1)
    for v in range(N, 0, -1):
        for u in children[v]:
            size[v] += size[u]
        children[v].sort(key=lambda u: -size[u])
    NEG = -10**18
    ans = [None] * (N + 1)

    def f(v, dp, first):  # first = dp が最初の空のものか
        if children[v]:
            heavy = children[v][0]
            result = f(heavy, dp, first)
            for u in children[v][1:]:
                result = [f(u, result[0], False)[0], f(u, result[1], False)[1]]
        else:
            result = [dp, dp]
        c, w = color[v], weight[v]
        # v を残す場合
        keep = np.full(X + 1, NEG, dtype=np.int64)
        keep[w:] = result[1 - c][:X + 1 - w] + beauty[v]
        if first:
            ans[v] = int(keep[X])
        result = list(result)
        result[c] = np.maximum(result[c], keep)
        return result

    empty = np.zeros(X + 1, dtype=np.int64)
    for v in range(1, N + 1):
        if ans[v] is None:
            f(v, empty, True)
    print("\n".join(map(str, ans[1:])))


main()
```

計算量：O(N^1.59 × X)

## 間違えやすいところ

- v 自身は必ず残します。v を残さない場合は、答えに入れてはいけません。

## 覚えておきたいこと

木の上のナップサックは、**dp を渡して1つずつ加える**。重い子を最初にすると、呼ぶ回数が減る。
