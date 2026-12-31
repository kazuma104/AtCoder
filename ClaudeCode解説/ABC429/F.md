# ABC429 F - Shortest Path Query

[問題ページ](https://atcoder.jp/contests/abc429/tasks/abc429_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3行の迷路は、もどらなくてよい**

## 問題の要約

3行 N 列の迷路があります。1マスの壁と道を入れかえるたびに、左上 (1, 1) から右下 (3, N) への最短の移動回数を答えてください（行けなければ −1）。

- N, Q ≤ 2×10^5

## 考え方

### 左へもどる必要はない

最短の道が左へもどるとすると、ある列の境目を「右、左、右」と3回通ります。3行しかないので、3行とも使っています。すると、その列の3マスは全部道なので、縦にまっすぐ下りた方が短くなります。だから、**左へもどる道は考えなくてよい**です。

### 列ごとの行列

1列の中では、「行 i から入って、行 j から出る」ときの縦の移動の回数は、間のマスが全部道なら |i − j|、壁があれば無限大です。これを 3×3 の表にします。

左の部分の表 X と右の部分の表 Y をつなぐと、

```
Z[i][j] = min_k ( X[i][k] + Y[k][j] )
```

です（右へ1つ進む回数は、全部で N − 1 回と決まっているので、最後に足す）。

この表を**セグメント木**で持てば、1マスの変更は O(27 log N) です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4
....
.##.
....
3
2 1
1 2
3 3
```

出力
```text
5
-1
-1
```

1 回目の後は、上の行を右へ進んで、右はしで下ります。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    S = [[c == "." for c in data[1 + i]] for i in range(3)]
    INF = 1 << 40
    size = 1
    while size < N:
        size *= 2
    # 表の 9 個の数を、9 本の配列で持つ
    X = [[0 if i == j else INF] * (2 * size) for i in range(3) for j in range(3)]
    X0, X1, X2, X3, X4, X5, X6, X7, X8 = X

    def column(c):
        v = c + size
        a, b, d = S[0][c], S[1][c], S[2][c]
        X0[v] = 0 if a else INF
        X4[v] = 0 if b else INF
        X8[v] = 0 if d else INF
        X1[v] = X3[v] = 1 if a and b else INF
        X5[v] = X7[v] = 1 if b and d else INF
        X2[v] = X6[v] = 2 if a and b and d else INF

    def join(v):
        l, r = 2 * v, 2 * v + 1
        a, b, c = X0[r], X1[r], X2[r]
        d, e, f = X3[r], X4[r], X5[r]
        g, h, i = X6[r], X7[r], X8[r]
        x, y, z = X0[l], X1[l], X2[l]
        X0[v] = min(min(x + a, y + d), min(z + g, INF))
        X1[v] = min(min(x + b, y + e), min(z + h, INF))
        X2[v] = min(min(x + c, y + f), min(z + i, INF))
        x, y, z = X3[l], X4[l], X5[l]
        X3[v] = min(min(x + a, y + d), min(z + g, INF))
        X4[v] = min(min(x + b, y + e), min(z + h, INF))
        X5[v] = min(min(x + c, y + f), min(z + i, INF))
        x, y, z = X6[l], X7[l], X8[l]
        X6[v] = min(min(x + a, y + d), min(z + g, INF))
        X7[v] = min(min(x + b, y + e), min(z + h, INF))
        X8[v] = min(min(x + c, y + f), min(z + i, INF))

    for c in range(N):
        column(c)
    for v in range(size - 1, 0, -1):
        join(v)
    out = []
    for i in range(5, 5 + 2 * int(data[4]), 2):
        r, c = int(data[i]) - 1, int(data[i + 1]) - 1
        S[r][c] = not S[r][c]
        column(c)
        v = (c + size) >> 1
        while v:
            join(v)
            v >>= 1
        x = X2[1]
        out.append(x + N - 1 if x < INF else -1)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q log N) × 27)

## 間違えやすいところ

- 4行以上の迷路では、左へもどる方が短いことがあります。

## 覚えておきたいこと

細長い迷路の変更は、**列ごとの「入る行 → 出る行」の表を、セグメント木でつなぐ**。
