# ABC399 C - Make it Forest

[問題ページ](https://atcoder.jp/contests/abc399/tasks/abc399_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：UnionFind で、いらない辺を数える**

## 問題の要約

単純なグラフから辺を取り除いて、輪のないグラフ（森）にします。最小で何本取り除けばよいですか。

- N, M ≤ 2×10^5

## 考え方

辺を1本ずつ見て、**UnionFind** でつないでいきます。

- 両はしがまだつながっていなければ、つないで残す（輪はできない）
- もうつながっていれば、その辺を加えると輪ができるので、取り除く

取り除いた本数が答えです。これより少なくできないことは、「森の辺の数は、頂点の数 − つながった部分の数」と決まっていることから分かります。

## 小さい例で確認

入力
```text
4 5
1 2
1 3
2 3
2 4
3 4
```

出力
```text
2
```

2−3 と 3−4 が輪を作ります。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


ans = 0
for _ in range(M):
    u, v = map(int, input().split())
    u, v = find(u), find(v)
    if u == v:
        ans += 1
    else:
        parent[u] = v
print(ans)
```

計算量：O((N + M) log N)

## 間違えやすいところ

- どの辺を残しても、残せる本数は同じです。

## 覚えておきたいこと

「輪をなくす」は、**UnionFind で、もうつながっている辺を数える**。
