# ABC334 G - Christmas Color Grid 2

[問題ページ](https://atcoder.jp/contests/abc334/tasks/abc334_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：取り除くと、いくつに分かれるか（関節点）**

## 問題の要約

赤と緑のマスがあります。緑のマスをランダムに1つ選んで赤に変えたとき、緑のかたまりの個数の期待値を求めてください（mod 998244353）。

- H, W ≤ 1000

## 考え方

E 問題と違い、緑を消すと、1つのかたまりが**いくつかに分かれる**ことがあります。まわりだけを見ても、遠くでつながっているかは分かりません。

### 深さ優先探索と low

緑のマスのグラフで深さ優先探索をして、

- `order[v]` = 訪れた順番
- `low[v]` = v の部分木から、木にない辺を1本使って行ける、一番小さい順番

を求めます。

頂点 v を取り除くと、`low[c] ≥ order[v]` となる子 c の部分木は、上とつながらなくなります。

- v が根でないとき：`（そのような子の個数） + 1` 個に分かれる
- v が根のとき：子の個数だけに分かれる（0 個なら、かたまりが1つ減る）

だから、かたまりの個数は、`c − 1 + （分かれた個数）` です。全部の緑のマスについて合計し、緑のマスの個数で割ります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 3
##.
#.#
#..
```

出力
```text
598946614
```

消した後の個数は 3, 2, 3, 1, 2 なので、平均は 11/5 です。

## コード

```python
import sys


def main():
    input = sys.stdin.readline
    H, W = map(int, input().split())
    w = W + 1  # 右と下を赤いマスで囲んで 1 列にする
    grid = []
    for _ in range(H):
        grid += [c == "#" for c in input().strip()] + [False]
    grid += [False] * w
    n = len(grid)
    step = (1, -1, w, -w)
    order = [0] * n  # 0 は、まだ訪れていないこと
    low = [0] * n
    parent = [-1] * n
    index = bytearray(n)  # 次に調べる方向
    time = 0
    green = total = c = 0
    parts = [0] * n  # 取り除いたときに、上と切れる子の個数
    for s in range(n):
        if not grid[s]:
            continue
        green += 1
        if order[s]:
            continue
        c += 1
        time += 1
        order[s] = low[s] = time
        v = s
        while v >= 0:
            if index[v] < 4:
                u = v + step[index[v]]
                index[v] += 1
                if grid[u]:
                    if not order[u]:
                        time += 1
                        order[u] = low[u] = time
                        parent[u] = v
                        v = u
                    elif u != parent[v] and order[u] < low[v]:
                        low[v] = order[u]
            else:
                p = parent[v]
                if p >= 0:
                    if low[v] < low[p]:
                        low[p] = low[v]
                    if low[v] >= order[p]:
                        parts[p] += 1
                v = p
    for v in range(n):
        if grid[v]:
            total += c - 1 + parts[v] + (1 if parent[v] >= 0 else 0)
    MOD = 998244353
    print(total * pow(green, MOD - 2, MOD) % MOD)


main()
```

計算量：O(HW)

## 間違えやすいところ

- まわりに何もない1マスだけのかたまりを消すと、個数は1減ります。

## 覚えておきたいこと

「1つ取り除くと、いくつに分かれるか」は、**深さ優先探索の low**（関節点）で求める。
