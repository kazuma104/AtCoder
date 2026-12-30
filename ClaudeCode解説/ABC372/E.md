# ABC372 E - K-th Largest Connected Components

[問題ページ](https://atcoder.jp/contests/abc372/tasks/abc372_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：かたまりごとに、大きい方から10個だけ持つ**

## 問題の要約

N 頂点のグラフに対して、「u と v の間に辺を加える」「v とつながっている頂点の中で、k 番目に大きい番号を答える（なければ −1）」を Q 回行ってください。

- N, Q ≤ 2×10^5、k ≤ 10

## 考え方

k が 10 以下なので、かたまりごとに、番号の**大きい方から 10 個**だけ覚えておけば十分です。

**UnionFind** の代表に、このリストを持たせます。2つのかたまりをつなぐときは、2つのリスト（合わせて 20 個以下）を合わせて並べ、上から 10 個を残します。

つなぐのは N − 1 回以下なので、十分速いです。

## 小さい例で確認

入力
```text
4 6
1 1 2
2 1 1
2 1 3
1 3 4
1 2 4
2 1 3
```

出力
```text
2
-1
2
```

最後は {4, 3, 2, 1} の3番目で 2 です。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
parent = list(range(N + 1))
top = [[v] for v in range(N + 1)]


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


for _ in range(Q):
    t, a, b = map(int, input().split())
    if t == 1:
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a
            top[a] = sorted(top[a] + top[b], reverse=True)[:10]
            top[b] = []
    else:
        best = top[find(a)]
        print(best[b - 1] if b <= len(best) else -1)
```

計算量：O((N + Q) × 10)

## 間違えやすいところ

- 全部の頂点を持つと、合わせるのに時間がかかることがあります。必要な 10 個だけにします。

## 覚えておきたいこと

「上から k 番目」で k が小さいなら、**上位 k 個だけ**を持って合わせる。
