# ABC211 E - Red Polyomino

[問題ページ](https://atcoder.jp/contests/abc211/tasks/abc211_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1マスずつ大きくする**

## 問題の要約

N×N のマス目の白いマスから、ちょうど K 個を選んで赤く塗ります。赤いマスが全部つながる塗り方は何通りですか。

- N, K ≤ 8

## 考え方

つながった形を、**1マスずつ大きくして**作ります。

1. 1マスの形を全部作る
2. それぞれの形に、隣の白いマスを1つ加えた形を全部作る
3. これを K−1 回繰り返す

同じ形が何度も作られるので、**集合（set）**に入れて重なりをなくします。

形は、マスに番号を付けて、整数のビットで表します。すると、同じ形は同じ整数になります。

形の数は、一番多い場合でも10万個くらいなので間に合います。

## 小さい例で確認

入力
```text
2
2
..
#.
```

出力
```text
2
```

上の2マスの組と、右の2マスの組です。

## コード

```python
N = int(input())
K = int(input())
grid = "".join(input() for _ in range(N))

near = [0] * (N * N)  # 隣の白いマスの集合
for v in range(N * N):
    r, c = divmod(v, N)
    for a, b in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
        if 0 <= a < N and 0 <= b < N and grid[a * N + b] == ".":
            near[v] |= 1 << (a * N + b)

shapes = {1 << v for v in range(N * N) if grid[v] == "."}
for _ in range(K - 1):
    bigger = set()
    for shape in shapes:
        around = 0  # 形の隣のマス
        rest = shape
        while rest:
            low = rest & -rest
            around |= near[low.bit_length() - 1]
            rest ^= low
        around &= ~shape
        while around:  # 1マスずつ加える
            low = around & -around
            bigger.add(shape | low)
            around ^= low
    shapes = bigger
print(len(shapes))
```

計算量：O(形の数 × K)

## 間違えやすいところ

- 64マスから8マスを選ぶ方法を全部調べると、約44億通りになります。

## 覚えておきたいこと

つながった形は、**1つずつ大きくして、集合で重なりを消す**。
