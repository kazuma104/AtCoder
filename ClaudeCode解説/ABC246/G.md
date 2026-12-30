# ABC246 G - Game on Tree 3

[問題ページ](https://atcoder.jp/contests/abc246/tasks/abc246_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二分探索と、先に消しておく必要のある数**

## 問題の要約

根付き木の根にコマがあります。毎回、青木君が好きな頂点を1つ 0 にしてから、高橋君がコマを子へ動かします。高橋君は好きなときに終えられ、そこに書かれた数が得点です。最善のときの得点を求めてください。

- N ≤ 2×10^5

## 考え方

### 答えを決める

「高橋君が x 点以上をとれるか」を考えて、**二分探索**します。x 以上の頂点を「危険な頂点」と呼びます。青木君は、コマが危険な頂点に着く前に、それを消さなければなりません。

### 先に消しておく必要のある数

`need[v]` = コマが v に**来る前に**、v の部分木の中で消しておかなければならない頂点の数、とします。

コマが v に来たら、青木君は1回消せます。その後、どの子にも行けるので、子の need の合計だけ消し終わっている必要があります。だから、

```
need[v] = max(子の need の合計 − 1, 0) + (v が危険なら 1)
```

根の need が 0 なら青木君が守りきれ、1 以上なら高橋君が x 点以上をとれます。

木の葉から根へ順に計算します。x の候補は A の値だけなので、二分探索は18回ほどです。

## 小さい例で確認

入力
```text
4
5 3 4
1 2
1 3
3 4
```

出力
```text
3
```

青木君が 5 を消すと、高橋君は 3 へ動き、そこで終えて 3 点です。

## コード

```python
import sys
input = sys.stdin.readline


def main():
    N = int(input())
    A = [0, 0] + list(map(int, input().split()))
    graph = [[] for _ in range(N + 1)]
    for _ in range(N - 1):
        u, v = map(int, input().split())
        graph[u].append(v)
        graph[v].append(u)
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for to in graph[v]:
            if to != parent[v]:
                parent[to] = v
                order.append(to)
    order.reverse()  # 葉から根へ

    def takahashi_wins(x):
        total = [0] * (N + 1)  # 子の need の合計
        for v in order:
            need = total[v] - 1 if total[v] > 0 else 0
            if A[v] >= x:
                need += 1
            total[parent[v]] += need
        return total[0] > 0  # 根の need

    values = [0] + sorted(set(A[2:]))
    ok, ng = 0, len(values)
    while ng - ok > 1:
        middle = (ok + ng) // 2
        if takahashi_wins(values[middle]):
            ok = middle
        else:
            ng = middle
    print(values[ok])


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 答えが 0 になることもあります（全部守られる場合）。

## 覚えておきたいこと

得点を取り合うゲームは、**「x 点以上か」に変えて二分探索**し、必要な手数を木の DP で数える。
