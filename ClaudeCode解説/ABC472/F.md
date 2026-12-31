# ABC472 F - Centroid of a Slice

[問題ページ](https://atcoder.jp/contests/abc472/tasks/abc472_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：三角形に分けた、面積と重心の累積和**

## 問題の要約

凸 N 角形の頂点が反時計回りに与えられます。Q 個の質問ごとに、頂点 u から v へ向かう直線の右側の部分の、重心を求めてください。

- N ≤ 3×10^4、Q ≤ 2×10^5

## 考え方

頂点は反時計回りなので、u から v への直線の右側は、頂点 `u, u+1, …, v` の多角形です。

### 多角形の重心

原点 O と、辺 (p_i, p_{i+1}) で作る三角形を考えます。外積 `c_i = x_i y_{i+1} − x_{i+1} y_i` は、向きも入れた面積の 2 倍です。三角形の重心は `(O + p_i + p_{i+1}) ÷ 3` なので、多角形の重心は、面積で重みを付けた平均

```
Σ c_i (p_i + p_{i+1}) ÷ （3 Σ c_i）
```

です（はみ出した分は、符号が逆になって消える）。

### 累積和

`c_i` と `c_i (p_i + p_{i+1})` の**累積和**を、2周分作っておきます。質問では、u から v までの差をとり、最後の辺 v → u の分だけを足します。

整数のまま計算し、最後に1回だけ割れば、誤差はほとんどありません。

## 小さい例で確認

入力
```text
4 1
0 0
3 0
3 3
0 3
1 3
```

出力
```text
2.0 1.0
```

(0,0), (3,0), (3,3) の三角形の重心です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    X = data[2:2 + 2 * N:2] * 2
    Y = data[3:3 + 2 * N:2] * 2
    C, SX, SY = [0], [0], [0]
    for i in range(2 * N - 1):
        c = X[i] * Y[i + 1] - X[i + 1] * Y[i]
        C.append(C[-1] + c)
        SX.append(SX[-1] + c * (X[i] + X[i + 1]))
        SY.append(SY[-1] + c * (Y[i] + Y[i + 1]))
    out = []
    p = 2 + 2 * N
    for i in range(p, p + 2 * Q, 2):
        u, v = data[i] - 1, data[i + 1] - 1
        if v < u:
            v += N
        c = X[v] * Y[u] - X[u] * Y[v]  # 最後の辺
        area = 3 * (C[v] - C[u] + c)
        x = SX[v] - SX[u] + c * (X[u] + X[v])
        y = SY[v] - SY[u] + c * (Y[u] + Y[v])
        out.append(f"{x / area} {y / area}")
    print("\n".join(out))


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- 頂点の平均ではありません。面積の重心です。

## 覚えておきたいこと

多角形の面積や重心は、**辺ごとの外積の合計**。続いた頂点の多角形なら、累積和で求まる。
