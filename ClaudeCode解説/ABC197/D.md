# ABC197 D - Opposite

[問題ページ](https://atcoder.jp/contests/abc197/tasks/abc197_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：中心のまわりに回転**

## 問題の要約

正 N 角形（N は偶数）の頂点 0 と、向かい側の頂点 N/2 の座標が分かっています。頂点 1 の座標を求めてください。

- N ≤ 100

## 考え方

向かい合う2つの頂点の**真ん中**が、正 N 角形の中心です。

頂点 1 は、頂点 0 を中心のまわりに、反時計回りに `360 ÷ N` 度回転した場所にあります。

中心から頂点 0 への向きを (dx, dy)、角度を θ とすると、回転した後は

```
(dx × cosθ − dy × sinθ, dx × sinθ + dy × cosθ)
```

です。これに中心の座標を足します。

## 小さい例で確認

入力
```text
4
1 1
2 2
```

出力
```text
2.0 1.0
```

中心は (1.5, 1.5)、90度回すと (2, 1) です。

## コード

```python
from math import sin, cos, pi

N = int(input())
x0, y0 = map(int, input().split())
x1, y1 = map(int, input().split())
cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
dx, dy = x0 - cx, y0 - cy
t = 2 * pi / N
print(cx + dx * cos(t) - dy * sin(t), cy + dx * sin(t) + dy * cos(t))
```

計算量：O(1)

## 間違えやすいところ

- Python の `sin` と `cos` は、度ではなくラジアンで角度を渡します。

## 覚えておきたいこと

点の回転は、**中心を原点に動かして**から回転の式を使う。
