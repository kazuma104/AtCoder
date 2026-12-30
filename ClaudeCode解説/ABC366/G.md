# ABC366 G - XOR Neighbors

[問題ページ](https://atcoder.jp/contests/abc366/tasks/abc366_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：連立方程式の答えの組を、ビットごとに割り当てる**

## 問題の要約

グラフの頂点に、1 以上 2^60 未満の整数を書きます。どの（次数が1以上の）頂点でも、隣の頂点の数の XOR が 0 になるように書けるか判定し、できれば1つ答えてください。

- N ≤ 60

## 考え方

### 1つのビットだけ考える

1つのビットを見ると、頂点ごとに 0 か 1 を決めて、「どの頂点でも、隣の 1 の個数が偶数」にする問題です。これは、mod 2 の**連立方程式**で、右側は全部 0 です。

**掃き出し法**で解くと、自由に決められる変数がいくつか残ります。自由な変数を1つだけ 1 にして、残りを決めた答えを、自由な変数の個数だけ作れます（**基底**）。

### 全部のビットに割り当てる

頂点に書く数が 0 になってはいけません。ビットは 60 個あって、基底は N ≤ 60 個以下なので、**基底1つにビット1つ**を割り当てます。

頂点 v が、どれか1つの基底で 1 なら、書く数は 0 になりません。どの基底でも 0 なら、どんな答えでも v は 0 なので、`No` です。

## 小さい例で確認

入力
```text
2 1
1 2
```

出力
```text
No
```

頂点 1 の隣は頂点 2 だけなので、頂点 2 が 0 になってしまいます。

## コード

```python
N, M = map(int, input().split())
rows = [0] * N
for _ in range(M):
    u, v = map(int, input().split())
    rows[u - 1] |= 1 << v - 1
    rows[v - 1] |= 1 << u - 1
# 掃き出し法
pivots = []  # (列, 行)
for c in range(N):
    k = len(pivots)
    for i in range(k, N):
        if rows[i] >> c & 1:
            rows[k], rows[i] = rows[i], rows[k]
            for j in range(N):
                if j != k and rows[j] >> c & 1:
                    rows[j] ^= rows[k]
            pivots.append(c)
            break
free = [c for c in range(N) if c not in pivots]
X = [0] * N
for bit, f in enumerate(free):  # f だけを 1 にした答え
    X[f] |= 1 << bit
    for i, c in enumerate(pivots):
        if rows[i] >> f & 1:
            X[c] |= 1 << bit
if 0 in X:
    print("No")
else:
    print("Yes")
    print(*X)
```

計算量：O(N²)（行の計算はビットでまとめて行う）

## 間違えやすいところ

- 辺のない頂点には条件がなく、自由に決められます。

## 覚えておきたいこと

XOR の条件は、**ビットごとの連立方程式**（mod 2 の掃き出し法）。基底ごとにビットを割り当てる。
