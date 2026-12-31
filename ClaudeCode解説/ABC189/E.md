# ABC189 E - Rotate and Flip

[問題ページ](https://atcoder.jp/contests/abc189/tasks/abc189_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：変換を先にまとめる**

## 問題の要約

N 個の駒全部に、「90度回転」「直線について対称移動」の操作を M 回行います。「A 番目の操作の後の、駒 B の位置」という質問に答えてください。

- N, M, Q ≤ 2×10^5

## 考え方

全部の駒を毎回動かすと、最大400億回になります。そこで、**操作の方をまとめます**。

どの操作の後でも、駒の位置は、元の位置 (x, y) を使って次の形で書けます。

```
新しい x = a × x + b × y + c
新しい y = d × x + e × y + f
```

操作をすると、この6つの数だけが変わります。今の位置を (X, Y) とすると、

- 時計回りに90度：`(X, Y) → (Y, −X)`
- 反時計回りに90度：`(X, Y) → (−Y, X)`
- 直線 x = p で対称：`(X, Y) → (2p − X, Y)`
- 直線 y = p で対称：`(X, Y) → (X, 2p − Y)`

それぞれの操作の後の6つの数を全部記録しておけば、質問には掛け算と足し算だけで答えられます。

## 小さい例で確認

入力
```text
1
1 2
2
1
3 2
2
1 1
2 1
```

出力
```text
2 -1
2 -1
```

時計回りで (2, −1)。x = 2 について対称にしても、同じ場所です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]

X = (1, 0, 0)  # 新しい x = 1*x + 0*y + 0
Y = (0, 1, 0)
history = [(X, Y)]


def minus(v):
    return (-v[0], -v[1], -v[2])


for _ in range(int(input())):
    op = list(map(int, input().split()))
    if op[0] == 1:
        X, Y = Y, minus(X)
    elif op[0] == 2:
        X, Y = minus(Y), X
    elif op[0] == 3:
        X = (-X[0], -X[1], 2 * op[1] - X[2])
    else:
        Y = (-Y[0], -Y[1], 2 * op[1] - Y[2])
    history.append((X, Y))

for _ in range(int(input())):
    a, b = map(int, input().split())
    X, Y = history[a]
    x, y = P[b - 1]
    print(X[0] * x + X[1] * y + X[2], Y[0] * x + Y[1] * y + Y[2])
```

計算量：O(N + M + Q)

## 間違えやすいところ

- 時計回りと反時計回りで、マイナスの付く場所が違います。

## 覚えておきたいこと

全員に同じ操作をするときは、**操作だけを合成**しておく。
