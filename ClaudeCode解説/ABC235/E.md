# ABC235 E - MST + 1

[問題ページ](https://atcoder.jp/contests/abc235/tasks/abc235_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：質問の辺も一緒に並べる**

## 問題の要約

グラフ G に、質問の辺を1本だけ加えたとき、最小全域木にその辺が使われるかを答えてください（質問は Q 個で、それぞれ別々に考える）。

- N, M, Q ≤ 2×10^5

## 考え方

**クラスカル法**では、辺を重みの小さい順に見て、「まだつながっていない2つを結ぶ辺」だけを使います。

質問の辺 (u, v, w) が使われる ⇔ 重みが **w より小さい G の辺**を全部見終わった時点で、u と v がまだつながっていない

そこで、G の辺と質問の辺を**まとめて重みの順に並べ**ます。

- G の辺 → 普通につなぐ
- 質問の辺 → つながっているかを確認するだけで、つながない（ほかの質問に影響しない）

## 小さい例で確認

入力
```text
3 2 2
1 2 1
2 3 5
1 3 3
1 3 7
```

出力
```text
Yes
No
```

重み3の時点では、1 と 3 はまだつながっていません。

## コード

```python
import sys
input = sys.stdin.readline

N, M, Q = map(int, input().split())
edges = []
for i in range(M + Q):
    a, b, c = map(int, input().split())
    edges.append((c, a, b, i - M))  # 質問の辺は番号が 0 以上
edges.sort()

parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


ans = [""] * Q
for c, a, b, i in edges:
    a, b = find(a), find(b)
    if i < 0:
        parent[a] = b
    else:
        ans[i] = "Yes" if a != b else "No"
print("\n".join(ans))
```

計算量：O((M + Q) log(M + Q))

## 間違えやすいところ

- 質問の辺でつないでしまうと、後の質問の答えが変わってしまいます。

## 覚えておきたいこと

たくさんの質問は、**まとめて並べ替えて**一度に処理する（オフライン）。
