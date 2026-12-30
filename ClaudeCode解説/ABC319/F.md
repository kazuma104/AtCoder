# ABC319 F - Fighter Takahashi

[問題ページ](https://atcoder.jp/contests/abc319/tasks/abc319_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：飲んだ薬の集合ごとに、一番強い状態を持つ**

## 問題の要約

根付き木の頂点に、敵（強さ s 以上なら倒せて、強さが g 増える）か薬（強さが g 倍になる）があります。強さ 1 で根から始めて、全部の敵を倒せるか判定してください。

- N ≤ 500、薬は10個以下

## 考え方

### 敵は、倒せるものから倒す

敵を倒して損をすることはないので、行ける場所の敵は、必要な強さの小さい順に、倒せるだけ倒します。

### 薬は、飲む順番を考える

薬は後で飲むほど得ですが、飲まないと先に進めないことがあります。薬は10個以下なので、「**飲んだ薬の集合**」を状態にします（`2^10` = 1024 通り）。

同じ集合なら、一番強い状態だけを覚えれば十分です。強い方は、弱い方が倒せる敵を全部倒せるからです。

それぞれの集合について、

1. 倒せる敵を全部倒す
2. 今行ける薬の1つを飲んで、次の集合へ進む

を行います。全部の薬を飲んだ状態で、全部の頂点を訪れていれば Yes です。

## 小さい例で確認

入力
```text
4
1 2 0 5
1 1 3 3
3 1 6 7
```

出力
```text
Yes
```

薬で強さが 5 になり、強さ 3 の敵を倒して 8、強さ 6 の敵も倒せます。

## コード

```python
from heapq import heappush, heappop


def main():
    N = int(input())
    children = [[] for _ in range(N)]
    info = [None]
    potion = {}  # 薬の頂点 → 番号
    for i in range(1, N):
        p, t, s, g = map(int, input().split())
        children[p - 1].append(i)
        info.append((t, s, g))
        if t == 2:
            potion[i] = len(potion)
    K = len(potion)
    best = [None] * (1 << K)  # (強さ, 訪れた頂点)
    best[0] = (1, [0])
    for S in range(1 << K):
        if best[S] is None:
            continue
        power, visited = best[S]
        visited = list(visited)
        inside = set(visited)
        enemies, potions = [], []

        def open_children(v):
            for u in children[v]:
                if u not in inside:
                    if info[u][0] == 1:
                        heappush(enemies, (info[u][1], u))
                    else:
                        potions.append(u)

        for v in visited:
            open_children(v)
        while enemies and enemies[0][0] <= power:
            u = heappop(enemies)[1]
            power += info[u][2]
            visited.append(u)
            inside.add(u)
            open_children(u)
        if S == (1 << K) - 1:
            print("Yes" if len(visited) == N else "No")
            return
        for u in potions:
            T = S | 1 << potion[u]
            x = power * info[u][2]
            if best[T] is None or best[T][0] < x:
                best[T] = (x, visited + [u])
    print("No")


main()
```

計算量：O(2^K × N log N)（K は薬の個数）

## 間違えやすいところ

- 行ける薬をすぐに全部飲むと、後で飲むより弱くなって失敗することがあります。

## 覚えておきたいこと

順番が大事なものが少しだけなら、**その集合を状態にして、一番よいものだけ**を残す。
