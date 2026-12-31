# ABC294 Ex - K-Coloring

[問題ページ](https://atcoder.jp/contests/abc294/tasks/abc294_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：色ではなく「同じ色かどうか」だけを覚える**

## 問題の要約

N 頂点 M 辺のグラフの頂点に、1〜K の数を書きます。辺で結ばれた頂点同士は違う数にする書き方は何通りですか（998244353 で割った余り）。

- N ≤ 30、M ≤ 30、K ≤ 10^9

## 考え方

K が大きいので、実際の数を覚えることはできません。必要なのは「どの頂点とどの頂点が**同じ数か**」だけです。

### 1頂点ずつ数を決める

頂点に順に数を書いていきます。覚えておくのは、「まだ数を書いていない隣がある頂点」（**境目の頂点**）だけです。ほかの頂点は、これからの選び方に関係しません。

状態は、境目の頂点を「同じ数のグループ」に分けたものです。新しい頂点に書く数は、

- どれかのグループと同じ数：そのグループに、隣の頂点がないときだけ → 1 通り
- どのグループとも違う数 → `K − グループの数` 通り

です。

### 状態は少ない

辺が30本しかないので、境目の頂点は少ないです。頂点の順番を、「境目が一番少なくなる頂点」から選んでいくと、境目は 5〜8 個くらいで済みます。グループ分けの方法も多くて数千通りです。

## 小さい例で確認

入力
```text
3 2 3
1 2
2 3
```

出力
```text
12
```

3 × 2 × 2 です。

## コード

```python
def main():
    N, M, K = map(int, input().split())
    MOD = 998244353
    near = [set() for _ in range(N)]
    for _ in range(M):
        u, v = map(int, input().split())
        near[u - 1].add(v - 1)
        near[v - 1].add(u - 1)

    rest = set(range(N))  # まだ数を書いていない頂点
    border = []  # 境目の頂点
    states = {(): 1}  # 境目の頂点ごとの、グループの番号
    while rest:
        # 書いた後の境目が一番少なくなる頂点を選ぶ
        def size_after(v):
            left = rest - {v}
            return sum(1 for u in border + [v] if near[u] & left)

        v = min(rest, key=size_after)
        rest.discard(v)
        keep = [i for i, u in enumerate(border + [v]) if near[u] & rest]
        new = {}
        for groups, ways in states.items():
            kinds = max(groups, default=-1) + 1
            bad = {g for g, u in zip(groups, border) if u in near[v]}
            for g in range(kinds + 1):
                if g in bad:
                    continue
                w = ways * (K - kinds) % MOD if g == kinds else ways
                if w == 0:
                    continue
                full = groups + (g,)
                # グループの番号を、出てくる順に付け直す
                name = {}
                key = tuple(name.setdefault(full[i], len(name)) for i in keep)
                new[key] = (new.get(key, 0) + w) % MOD
        border = [(border + [v])[i] for i in keep]
        states = new
    print(sum(states.values()) % MOD)


main()
```

計算量：O(N × 状態の数 × 境目の大きさ)

## 間違えやすいところ

- K がグループの数より小さいと、新しい数は選べません（掛ける数が 0 になる）。グループの数は K を超えないので、マイナスにはなりません。

## 覚えておきたいこと

色の塗り分けは、「**境目の頂点が、どう同じ色に分かれているか**」だけを覚える。
