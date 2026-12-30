# ABC238 E - Range Sums

[問題ページ](https://atcoder.jp/contests/abc238/tasks/abc238_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：累積和を頂点にしたグラフ**

## 問題の要約

長さ N の数列の、Q 個の区間の合計が分かります。それだけから、全体の合計が必ず分かるか判定してください。

- N, Q ≤ 2×10^5

## 考え方

累積和を S_0, S_1, …, S_N とすると、l 〜 r 番目の合計は `S_r − S_{l−1}` です。

つまり、1つの情報は「**S_{l−1} と S_r の差が分かる**」という意味です。知りたいのは `S_N − S_0` です。

S_0〜S_N を頂点とし、差が分かる2つを辺で結ぶと、**つながっている頂点同士の差は全部分かります**（途中の差を足し引きすればよい）。つながっていなければ、片方のかたまり全体をずらせるので、分かりません。

だから、頂点 0 と N がつながっているかを Union-Find で調べます。

## 小さい例で確認

入力
```text
3 3
1 2
2 3
2 2
```

出力
```text
Yes
```

0-2, 1-3, 1-2 で、0 と 3 がつながります。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


for _ in range(Q):
    l, r = map(int, input().split())
    parent[find(l - 1)] = find(r)
print("Yes" if find(0) == find(N) else "No")
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 左端は l ではなく **l − 1** です。

## 覚えておきたいこと

区間の合計の情報は、**累積和の2点を結ぶ辺**。
