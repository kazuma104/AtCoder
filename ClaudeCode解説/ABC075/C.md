# ABC075 C - Bridge

[問題ページ](https://atcoder.jp/contests/abc075/tasks/abc075_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辺を除いて連結か調べる**

## 問題の要約

連結なグラフで、取り除くとグラフがばらばらになる辺（橋）の本数を求めてください。

- N ≤ 50、M ≤ 50

## 考え方

辺は最大50本なので、**1本ずつ取り除いて**調べます。

残りの辺だけを使って、Union-Find で頂点をつなぎます。全部の頂点が1つのグループにならなければ、その辺は橋です。

グループの数は、最初 N 個で、違うグループをつなぐたびに1減ります。最後に1より大きければ、ばらばらです。

## 小さい例で確認

入力
```text
4 4
1 2
2 3
1 3
3 4
```

出力
```text
1
```

1, 2, 3 は輪になっているので、どれを除いてもつながったままです。3–4 だけが橋です。

## コード

```python
N, M = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(M)]


def is_connected(edge_list):
    parent = list(range(N + 1))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    groups = N
    for a, b in edge_list:
        a, b = find(a), find(b)
        if a != b:
            parent[a] = b
            groups -= 1
    return groups == 1


count = 0
for i in range(M):
    if not is_connected(edges[:i] + edges[i + 1:]):
        count += 1
print(count)
```

計算量：O(M² × N) 以下

## 間違えやすいところ

- 「つながる頂点が1つだけの辺」だけが橋とは限りません。大きなかたまり2つを結ぶ辺も橋です。

## 覚えておきたいこと

小さいグラフなら、**1本ずつ除いて調べ直す**だけでよい。
