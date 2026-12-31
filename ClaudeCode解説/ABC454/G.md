# ABC454 G - Mode in the Subtree

[問題ページ](https://atcoder.jp/contests/abc454/tasks/abc454_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい子の分を残して、小さい方だけを加える**

## 問題の要約

N 頂点の根付き木の、頂点ごとの色が与えられます。全部の頂点 v について、「v の部分木の中で、一番多い色の個数 m」と「その個数の色が何種類あるか k」を求め、決められた式で合計してください。入力は、乱数の式で作られます。

- N ≤ 2.5×10^6

## 考え方

頂点ごとに部分木を全部数えると、N² になることがあります。**大きい子の結果を使い回します**（重い子を残す方法）。

### 並べ方

頂点ごとに、部分木が一番大きい子（**重い子**）を決めます。根から、重い子を先に回る順番に、頂点を1列に並べます。すると、

- 部分木は、列の中の続いた区間になる
- 重い子をたどっていく道（**重い道**）も、続いた場所に並ぶ

### 数え方

重い道を1本ずつ、一番下から上へ進みます。色ごとの個数の表を持ち、

1. 自分の色を1つ加える
2. 重い子以外の子の部分木を、全部加える（区間が、右へのびるだけ）
3. 今の m と k を記録する

加えるたびに、個数が m をこえたら `m を更新、k = 1`、m と同じなら `k に 1 を足す` とします。1本の道が終わったら、加えた分を消します。

頂点が加えられる回数は、「自分から根までの道にある、重い道の本数」です。重くない子へ移ると、部分木の大きさは半分以下になるので、`log N` 回以下です。

部分木が自分だけの頂点は、m = k = 1 とすぐに分かります。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 1 5 1
1 1 2 2
1 2 1 2 2
```

出力
```text
48
```

(m, k) は、頂点 1 が (3, 1)、頂点 2 が (3, 1)、葉が (1, 1) です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, state, M, F = data[:4]
    parent = [0, 0] + data[4:3 + M]
    for i in range(2, N + 1):
        if i > M:
            parent.append(state % (i - 1) + 1)
            state = (state * 1103515245 + 12345) & 2147483647
    color = [0] + data[3 + M:3 + 2 * M]
    for i in range(1, N + 1):
        if i > M:
            color.append(state % F + 1)
            state = (state * 1103515245 + 12345) & 2147483647

    size = [1] * (N + 1)
    for i in range(N, 1, -1):
        size[parent[i]] += size[i]
    heavy = [0] * (N + 1)  # 重い子
    size[0] = 0
    for i in range(2, N + 1):
        p = parent[i]
        if size[i] > size[heavy[p]]:
            heavy[p] = i
    # 重い子を先に回る順番での場所
    place = [0] * (N + 1)
    free = [0] * (N + 1)  # 重くない子を、次に置く場所
    line = [0] * N  # 場所 -> 色
    free[1] = 1 + size[heavy[1]]
    line[0] = color[1]
    for i in range(2, N + 1):
        p = parent[i]
        if heavy[p] == i:
            x = place[p] + 1
        else:
            x = free[p]
            free[p] = x + size[i]
        place[i] = x
        free[i] = x + 1 + size[heavy[i]]
        line[x] = color[i]

    count = [0] * (N + 1)
    ans = 0
    for top in range(1, N + 1):
        if top > 1 and heavy[parent[top]] == top:
            continue
        if size[top] == 1:
            ans += (1 ^ top) * (1 ^ top)
            continue
        path = []
        v = top
        while v:
            path.append(v)
            v = heavy[v]
        end = place[path[-1]] + 1  # 区間の右はし
        m = k = 0
        while path:
            v = path.pop()
            x = place[v]
            c = line[x]
            n = count[c] + 1
            count[c] = n
            if n > m:
                m, k = n, 1
            elif n == m:
                k += 1
            stop = x + size[v]
            while end < stop:
                c = line[end]
                n = count[c] + 1
                count[c] = n
                if n > m:
                    m, k = n, 1
                elif n == m:
                    k += 1
                end += 1
            ans += (m ^ v) * (k ^ v)
        for x in range(place[top], end):
            count[line[x]] = 0
        ans %= 998244353
    print(ans % 998244353)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 個数を減らすと、m と k を正しくもどせません。道が終わるたびに、全部 0 にします。

## 覚えておきたいこと

部分木ごとの集計は、**一番大きい子の結果を残し、ほかを加え直す**。加え直す回数は log N 以下。
