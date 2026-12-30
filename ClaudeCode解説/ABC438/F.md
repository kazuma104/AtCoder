# ABC438 F - Sum of Mex

[問題ページ](https://atcoder.jp/contests/abc438/tasks/abc438_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：0〜k−1 を全部通るパスを数える**

## 問題の要約

頂点に 0〜N−1 の番号が付いた木があります。f(i, j) = 「i から j へのパスに含まれない頂点の、最小の番号」です。全部の組 i ≤ j について、f の合計を求めてください。

- N ≤ 2×10^5

## 考え方

f(i, j) が k 以上なのは、パスが頂点 `0, 1, …, k − 1` を**全部通る**ときです。だから、

```
Σ f(i, j) = Σ_{k = 1}^{N} （0〜k−1 を全部通るパスの個数）
```

### k = 1

頂点 0 を通るパスの個数です。0 を根にすると、「全部の組」から「同じ子の部分木の中の組」を引けばよいです（i = j も数える）。

### k ≥ 2

0〜k−1 が1本のパスの上に並んでいる間だけ、個数は 0 でなくなります。そのパスのはしを a, b とします。k を増やすとき、頂点 v = k − 1 から根の方へ、もうパスに入っている頂点まで登ります。

- v がもうパスに入っている：何も変わらない
- 着いた所が、はしの a か b（または、まだ片方しか伸びていないときの根 0）：はしを v に変える
- それ以外：1本のパスにならないので、終わり

パスを全部通る組の個数は、

- 両側に伸びている：（a の部分木の大きさ）×（b の部分木の大きさ）
- 片方が 0 のまま：（b の部分木の大きさ）×（N − 0 から b の方の子の部分木の大きさ）

登るときに通る頂点は1回ずつなので、全体で O(N) です。

## 小さい例で確認

入力
```text
3
0 1
0 2
```

出力
```text
7
```

f は (0,0) が 1、(1,1) と (2,2) が 0、(0,1) が 2、(0,2) が 1、(1,2) が 3 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N)]
    for u, v in zip(data[1::2], data[2::2]):
        graph[u].append(v)
        graph[v].append(u)
    parent = [-1] * N
    order = [0]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    size = [1] * N
    for v in reversed(order[1:]):
        size[parent[v]] += size[v]
    ans = N * (N + 1) // 2 - sum(size[c] * (size[c] + 1) // 2 for c in graph[0])
    on_path = [False] * N
    on_path[0] = True
    ends = [0, 0]  # パスの両はし（0 は、まだ伸びていない）
    other = [N, N]  # はしが 0 のままのときに、反対のはしとして選べる頂点の数
    for v in range(1, N):
        if not on_path[v]:
            x = v
            last = v
            while not on_path[x]:
                on_path[x] = True
                last = x
                x = parent[x]
            if x == ends[0]:
                k = 0
            elif x == ends[1]:
                k = 1
            else:
                break
            if x == 0:  # 根から新しく伸びる。last は根の子
                other[1 - k] = N - size[last]
            ends[k] = v
        a = size[ends[0]] if ends[0] else other[0]
        b = size[ends[1]] if ends[1] else other[1]
        ans += a * b
    print(ans)


main()
```

計算量：O(N)

## 間違えやすいところ

- i = j の組も数えます。

## 覚えておきたいこと

最小の「ない番号」（mex）の合計は、**k 以上になる組の数を、k ごとに足す**。
