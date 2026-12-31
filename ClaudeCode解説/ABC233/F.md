# ABC233 F - Swap and Sort

[問題ページ](https://atcoder.jp/contests/abc233/tasks/abc233_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：葉から順に正しい数を入れる**

## 問題の要約

順列 P を小さい順に並べ替えます。使えるのは、決まった M 種類の「a_i 番目と b_i 番目の入れ替え」だけです。5×10^5 回以下でできるなら、方法を1つ答えてください。

- N ≤ 1000

## 考え方

場所を頂点、入れ替えを辺とするグラフを考えます。

### できるかどうか

つながっている場所の間なら、どこへでも数を運べます。だから、「数 i が今ある場所」と「場所 i」が、全部の i でつながっていればできます。

### 作り方

つながりごとに**木**（つながりに必要な辺だけ）を作ります。

1. 木の**葉** v を1つ選ぶ
2. 数 v がある場所から、葉 v まで、木の道に沿って入れ替えながら運ぶ
3. 葉 v は完成したので、木から取り除く

葉はほかの場所への道の途中にならないので、取り除いても困りません。

回数は、1つ目で最大 N−1 回、2つ目で N−2 回、… なので、合計は最大 `N(N−1)/2` = 499500 回で、制限以内です。

## 小さい例で確認

入力
```text
3
3 1 2
2
1 2
2 3
```

出力
```text
2
1 2
```

1番目と2番目を入れ替えて 1 3 2、次に2番目と3番目で 1 2 3 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    N = data[0]
    P = [0] + data[1:N + 1]
    M = data[N + 1]
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    tree = [[] for _ in range(N + 1)]
    for i in range(M):
        a, b = data[N + 2 + 2 * i], data[N + 3 + 2 * i]
        x, y = find(a), find(b)
        if x != y:  # 木に使う辺
            parent[x] = y
            tree[a].append((b, i + 1))
            tree[b].append((a, i + 1))
    if any(find(i) != find(P[i]) for i in range(1, N + 1)):
        print(-1)
        return

    # 根から順に並べると、逆の順番では必ず葉から取り除ける
    order = []
    seen = [False] * (N + 1)
    for root in range(1, N + 1):
        if not seen[root]:
            seen[root] = True
            queue = [root]
            for v in queue:
                for to, _ in tree[v]:
                    if not seen[to]:
                        seen[to] = True
                        queue.append(to)
            order += queue

    removed = [False] * (N + 1)
    answer = []
    for v in reversed(order):
        # v から、数 v がある場所までの道を探す
        before = {v: (0, 0)}
        queue = [v]
        for u in queue:
            if P[u] == v:
                break
            for to, e in tree[u]:
                if not removed[to] and to not in before:
                    before[to] = (u, e)
                    queue.append(to)
        while u != v:  # 道に沿って運ぶ
            to, e = before[u]
            P[u], P[to] = P[to], P[u]
            answer.append(e)
            u = to
        removed[v] = True
    print(len(answer))
    print(*answer)


main()
```

計算量：O(N² + M log N)

## 間違えやすいところ

- 葉ではない頂点を先に取り除くと、木が分かれてしまい、運べなくなることがあります。

## 覚えておきたいこと

木の上で並べ替えるときは、**葉から順に完成させて取り除く**。
