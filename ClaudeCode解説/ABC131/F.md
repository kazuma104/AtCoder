# ABC131 F - Must Be Rectangular!

[問題ページ](https://atcoder.jp/contests/abc131/tasks/abc131_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：x と y をつなぐ**

## 問題の要約

平面に N 個の点があります。長方形の4つの角のうち3つに点があれば、残りの1つに点を足せます。最大で何回できますか。

- N ≤ 10^5、座標は 10^5 以下

## 考え方

### 点を「辺」と見る

点 (x, y) を、「x 座標の頂点」と「y 座標の頂点」を結ぶ**辺**と考えます。

長方形の3つの角があるとき、x1–y1、x1–y2、x2–y1 の3本の辺があり、残りの x2–y2 の辺を足せます。

### 最後の形

これを繰り返すと、**つながっているグループ**の中では、全部の x と全部の y が結ばれます。グループの x の種類が a 個、y の種類が b 個なら、最後は `a × b` 個の点になります。

足せる回数は、最後の点の数から、最初の N 個を引いたものです。

```
答え = Σ(a × b) − N
```

グループは Union-Find で求めます。

## 小さい例で確認

入力
```text
3
1 1
3 1
3 4
```

出力
```text
1
```

x は {1,3}、y は {1,4} が1つのグループで、2×2 = 4 点になります。4−3 = 1 回です。

## コード

```python
import sys
input = sys.stdin.readline

SIZE = 10**5 + 1
parent = list(range(2 * SIZE))  # x はそのまま、y は SIZE を足した番号


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


N = int(input())
xs, ys = set(), set()
for _ in range(N):
    x, y = map(int, input().split())
    xs.add(x)
    ys.add(y + SIZE)
    a, b = find(x), find(y + SIZE)
    if a != b:
        parent[a] = b

count_x = [0] * (2 * SIZE)
count_y = [0] * (2 * SIZE)
for x in xs:
    count_x[find(x)] += 1
for y in ys:
    count_y[find(y)] += 1
print(sum(a * b for a, b in zip(count_x, count_y)) - N)
```

計算量：O(N log N)

## 間違えやすいところ

- x 座標と y 座標で同じ数があっても、別の頂点として扱います。

## 覚えておきたいこと

平面の点は、**x と y を結ぶ辺**と見るとグラフの問題になる。
