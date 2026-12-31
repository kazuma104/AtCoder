# ABC179 F - Simplified Reversi

[問題ページ](https://atcoder.jp/contests/abc179/tasks/abc179_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：境界を覚える**

## 問題の要約

N×N の盤で、中央の (N−2)×(N−2) に黒い石、一番下の行と一番右の列に白い石があります。上の辺か左の辺に白い石を置くと、次の白い石までの間の黒が白に変わります。Q 回の操作の後の、黒い石の数を求めてください。

- N, Q ≤ 2×10^5

## 考え方

### 列に置くとき（タイプ1）

列 x の上から白くすると、一番近い白い石の行まで、黒が白に変わります。変わる個数は `その行 − 2` です。

### 黒い長方形

「まだどこも白くなっていない、左上の長方形」を考えます。その高さ（白い行の位置）を `bottom`、幅（白い列の位置）を `right` とします。

- 列 x が `right` より**左**のとき：列 x の下の白は `bottom` の行にある。白くすると、長方形の右端が x に縮む。このとき、x 〜 right−1 の列の「一番近い白い行」は、`bottom` に決まる（この後、もう変わらない）
- 列 x が `right` 以上のとき：その列の一番近い白い行は、もう記録されている

行に置くとき（タイプ2）も、縦と横を入れ替えて同じです。

記録する列は、右端が縮むたびに1回だけなので、全体で O(N + Q) です。

## 小さい例で確認

入力
```text
5 2
1 3
2 3
```

出力
```text
5
```

列3で3個、行3で1個が白になり、9 − 4 = 5 個です。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
bottom = right = N  # まだ白くなっていない長方形の、下と右の境界
down = [N] * (N + 1)  # 列ごとの、一番近い白い行
side = [N] * (N + 1)  # 行ごとの、一番近い白い列
black = (N - 2)**2
for _ in range(Q):
    kind, x = map(int, input().split())
    if kind == 1:
        while right > x:  # 長方形の右端を縮める
            right -= 1
            down[right] = bottom
        black -= down[x] - 2
    else:
        while bottom > x:
            bottom -= 1
            side[bottom] = right
        black -= side[x] - 2
print(black)
```

計算量：O(N + Q)

## 間違えやすいところ

- 石を1つずつ変えると、最大で約400億回になります。

## 覚えておきたいこと

縮んでいく長方形は、**境界の位置だけ**を覚える。
