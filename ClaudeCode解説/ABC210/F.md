# ABC210 F - Coprime Solitaire

[問題ページ](https://atcoder.jp/contests/abc210/tasks/abc210_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2-SAT と「多くても1つ」**

## 問題の要約

N 枚のカードの表に A_i、裏に B_i が書かれています。裏返すカードを選んで、見えている数がどの2つも互いに素になるようにできるか判定してください。

- N ≤ 3×10^4、数 ≤ 2×10^6

## 考え方

### 条件を言いかえる

どの2つも互いに素 ⇔ どの素数 p についても、**見えている p の倍数は多くても1枚**

カードごとに「表か裏か」の2択なので、**2-SAT** という問題になります。2-SAT は「A なら必ず B」という矢印だけで条件を書き、矛盾がないかを調べます。

### 「多くても1つ」を少ない矢印で書く

p の倍数が書かれた面が k 個あるとき、全部の組について「片方が見えたら、もう片方は見えない」と書くと、矢印が k² 本になってしまいます。

そこで、「**ここまでに見えているものがあった**」という新しい変数 `s_1, s_2, ...` を作ります。

- 面 j が見えている → s_j は「はい」
- s_j が「はい」 → s_{j+1} も「はい」
- s_j が「はい」 → 面 j+1 は見えない

これなら矢印は約 3k 本です。それぞれの矢印には、逆の「B でなければ A でない」も加えます。

### 矛盾を調べる

「x」と「x でない」が、矢印でお互いに行き来できる（同じ**強連結成分**に入る）と矛盾です。1つも矛盾がなければ `Yes` です。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
2 3
4 5
```

出力
```text
Yes
```

1枚目を裏返して 3、2枚目は 4 のままでよいです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    MAX = max(data[1:]) + 1

    # 一番小さい素因数
    small = [0] * MAX
    for p in range(2, MAX):
        if p * p >= MAX:
            break
        if small[p] == 0:
            for x in range(p * p, MAX, p):
                if small[x] == 0:
                    small[x] = p

    # 変数 v の「はい」を 2v、「いいえ」を 2v+1 とする。反対は ^1
    # カード i が表なら 2i、裏なら 2i+1
    faces = {}  # 素数 → その倍数が書かれた面
    for i in range(N):
        for side in (0, 1):
            x = data[1 + 2 * i + side]
            while x > 1:
                p = small[x] or x
                faces.setdefault(p, []).append(2 * i + side)
                while x % p == 0:
                    x //= p

    graph = [[] for _ in range(2 * N)]

    def arrow(a, b):  # a なら b（逆に、b でなければ a でない）
        graph[a].append(b)
        graph[b ^ 1].append(a ^ 1)

    for literals in faces.values():
        before = -1
        for f in literals:
            s = len(graph)  # 「ここまでに見えているものがあった」
            graph.append([])
            graph.append([])
            arrow(f, s)
            if before >= 0:
                arrow(before, s)
                arrow(before, f ^ 1)
            before = s

    # 強連結成分分解（Tarjan の方法を、再帰なしで）
    SIZE = len(graph)
    order = [0] * SIZE  # 訪れた順番（0 はまだ）
    low = [0] * SIZE
    group = [-1] * SIZE
    used = [0] * SIZE  # 調べ終わった矢印の数
    path = []
    time = 0
    for root in range(SIZE):
        if order[root]:
            continue
        time += 1
        order[root] = low[root] = time
        path.append(root)
        stack = [root]
        while stack:
            v = stack[-1]
            if used[v] < len(graph[v]):
                to = graph[v][used[v]]
                used[v] += 1
                if order[to] == 0:
                    time += 1
                    order[to] = low[to] = time
                    path.append(to)
                    stack.append(to)
                elif group[to] < 0:
                    low[v] = min(low[v], order[to])
            else:
                stack.pop()
                if low[v] == order[v]:  # 1つの成分が決まる
                    while True:
                        u = path.pop()
                        group[u] = v
                        if u == v:
                            break
                if stack:
                    p = stack[-1]
                    low[p] = min(low[p], low[v])

    ok = all(group[2 * i] != group[2 * i + 1] for i in range(SIZE // 2))
    print("Yes" if ok else "No")


main()
```

計算量：O(最大値 log log + N log(最大値))

## 間違えやすいところ

- 同じカードの表と裏が、同じ素数の倍数のこともありますが、片方しか見えないので問題ありません。

## 覚えておきたいこと

2択の条件は **2-SAT**。「多くても1つ」は**累積の変数**を作ると少ない矢印で書ける。
