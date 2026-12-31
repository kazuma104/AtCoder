# ABC219 G - Propagation

[問題ページ](https://atcoder.jp/contests/abc219/tasks/abc219_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つながりの多い頂点は後回し**

## 問題の要約

グラフの頂点 i に数 i が書かれています。「頂点 x の数を、隣の全部の頂点に書き写す」という操作を Q 回行った後の、全部の数を答えてください。

- N, M, Q ≤ 2×10^5

## 考え方

隣の頂点が20万個ある頂点が何度も選ばれると、毎回全部に書き写すのは遅すぎます。

### 頂点を2種類に分ける（平方分割）

- **つながりの少ない頂点**（600本以下）：そのまま、隣に全部書き写す
- **つながりの多い頂点**（600本より多い）：書き写さず、「何回目の操作で、何の数を配ったか」だけを**記録**する

辺は全部で 20万本（両端で40万）なので、つながりの多い頂点は多くても約 660 個です。

### 今の数を知る

頂点 v の本当の数は、次の中で**一番新しいもの**です。

- 直接書き写された数
- 隣の「つながりの多い頂点」が配った数

だから、隣の「つながりの多い頂点」だけのリストを作っておき、それを全部調べます。

どちらも1回が約600回で済みます。全体で最大約1億回になるので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 2 2
1 2
2 3
1 2
```

出力
```text
1 1 1
```

1 → 2 に書き写し、次に 2 の数（1）が 1 と 3 に写ります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[:3]
    graph = [[] for _ in range(N + 1)]
    for i in range(3, 3 + 2 * M, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    BORDER = 600
    large = [len(g) > BORDER for g in graph]
    near_large = [[to for to in g if large[to]] for g in graph]

    value = list(range(N + 1))  # 直接書かれた数
    when = [0] * (N + 1)  # それが何回目の操作か
    sent = [0] * (N + 1)  # 多い頂点が配った数
    sent_when = [0] * (N + 1)

    def update(v):
        # v の数を、一番新しいものにする
        for u in near_large[v]:
            if sent_when[u] > when[v]:
                when[v] = sent_when[u]
                value[v] = sent[u]

    for t, x in enumerate(data[3 + 2 * M:], 1):
        update(x)
        if large[x]:
            sent[x] = value[x]
            sent_when[x] = t
        else:
            new = value[x]
            for to in graph[x]:
                value[to] = new
                when[to] = t
    for v in range(1, N + 1):
        update(v)
    print(*value[1:])


main()
```

計算量：O((N + Q)√M)

## 間違えやすいところ

- 配る前に、自分の数を最新にしておく必要があります。

## 覚えておきたいこと

つながりの数がばらばらのグラフは、**多い頂点と少ない頂点で処理を変える**。
