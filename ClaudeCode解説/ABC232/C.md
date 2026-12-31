# ABC232 C - Graph Isomorphism

[問題ページ](https://atcoder.jp/contests/abc232/tasks/abc232_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：番号の付け替えを全部試す**

## 問題の要約

2つのグラフ（頂点 N 個、辺 M 本）が、番号を付け替えれば同じになるか判定してください。

- N ≤ 8

## 考え方

番号の付け替えは `8!` = 40320 通りしかないので、全部試します。

付け替え P について、高橋君の辺 (a, b) を (P[a], P[b]) に変えたものが、全部青木君の辺に入っていれば同じ形です。辺の数が同じなので、逆の確認はいりません。

## 小さい例で確認

入力
```text
3 2
1 2
2 3
1 2
1 3
```

出力
```text
Yes
```

真ん中の頂点を 2 → 1 に付け替えます。

## コード

```python
from itertools import permutations

N, M = map(int, input().split())
first = [tuple(map(int, input().split())) for _ in range(M)]
second = set()
for _ in range(M):
    c, d = map(int, input().split())
    second.add((c, d))
    second.add((d, c))

answer = "No"
for P in permutations(range(1, N + 1)):
    if all((P[a - 1], P[b - 1]) in second for a, b in first):
        answer = "Yes"
        break
print(answer)
```

計算量：O(N! × M)

## 間違えやすいところ

- 辺の両方の向きを集合に入れておきます。

## 覚えておきたいこと

8個までなら、**番号の付け替えを全部試せる**。
