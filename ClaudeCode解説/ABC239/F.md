# ABC239 F - Construct Highway

[問題ページ](https://atcoder.jp/contests/abc239/tasks/abc239_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：余っている手を組み合わせる**

## 問題の要約

N 個の街に M 本の道路があります。あと N−M−1 本作って、全部の街がつながり、街 i の道路がちょうど D_i 本になるようにしてください（無理なら −1）。

- N ≤ 2×10^5

## 考え方

### できる条件

道路は最後に N−1 本で、全部つながるので、**木**になります。木の道路の端の合計は `2(N−1)` なので、`ΣD = 2(N−1)` でなければなりません。また、今の道路に**輪**があってはいけません。

街 i は、あと `D_i − (今の本数)` 本の道路が必要です。マイナスなら無理です。

### かたまりをつなぐ

今つながっているかたまりごとに、必要な「手」のリストを作ります。手が 0 本のかたまりがあると、つなげません。

- 手が1本だけのかたまり → 「1本のグループ」に入れておく
- 手が2本以上のかたまり → 1本を残して、ほかの手を「1本のグループ」のかたまりとつなぐ。残った1本で、また「1本のグループ」に入る

最後に「1本のグループ」が2つ残るので、それをつなげば完成です。

## 小さい例で確認

入力
```text
4 1
1 2 2 1
2 3
```

出力
```text
3 4
1 2
```

2と3は、それぞれあと1本必要です。

## コード

```python
import sys
input = sys.stdin.readline


def main():
    N, M = map(int, input().split())
    D = list(map(int, input().split()))
    if sum(D) != 2 * (N - 1):
        print(-1)
        return
    parent = list(range(N))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for _ in range(M):
        a, b = map(int, input().split())
        a -= 1
        b -= 1
        D[a] -= 1
        D[b] -= 1
        a, b = find(a), find(b)
        if a == b:  # 輪がある
            print(-1)
            return
        parent[a] = b
    if min(D) < 0:
        print(-1)
        return

    hands = [[] for _ in range(N)]  # かたまりごとの、余っている手
    for v in range(N):
        hands[find(v)] += [v] * D[v]
    ones = []
    many = []
    for v in range(N):
        if parent[v] == v:
            if not hands[v]:
                print(-1)
                return
            if len(hands[v]) == 1:
                ones.append(hands[v][0])
            else:
                many.append(hands[v])
    roads = []
    for hand in many:
        while len(hand) > 1:
            roads.append((hand.pop(), ones.pop()))
        ones.append(hand[0])
    roads.append((ones[0], ones[1]))
    for a, b in roads:
        print(a + 1, b + 1)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 手の数の合計は `2 × (かたまりの数 − 1)` になるので、「1本のグループ」が途中で足りなくなることはありません。

## 覚えておきたいこと

次数が決まった木は、**次数1のものと、2以上のものを組み合わせて**作る。
