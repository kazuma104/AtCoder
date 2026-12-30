# ABC168 C - : (Colon)

[問題ページ](https://atcoder.jp/contests/abc168/tasks/abc168_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：針の先の座標**

## 問題の要約

時針の長さが A、分針の長さが B のアナログ時計が H 時 M 分のとき、針の先同士の距離を求めてください。

## 考え方

針の角度を求め、三角関数で先の座標を計算します。

- 時針：12時間で1周。`(60H + M) ÷ 720` 周
- 分針：1時間で1周。`M ÷ 60` 周

1周は `2π` ラジアンです。角度 θ、長さ r の針の先は `(r × cos θ, r × sin θ)` です。

2つの点の距離を求めれば答えです。

## 小さい例で確認

入力
```text
3 4 9 0
```

出力
```text
5.0
```

90度なので、3:4:5 の直角三角形です。

## コード

```python
from math import cos, sin, pi, hypot

A, B, H, M = map(int, input().split())
hour = 2 * pi * (60 * H + M) / 720
minute = 2 * pi * M / 60
x = A * cos(hour) - B * cos(minute)
y = A * sin(hour) - B * sin(minute)
print(hypot(x, y))
```

計算量：O(1)

## 間違えやすいところ

- 時針は、分が進む間にも少しずつ動きます。

## 覚えておきたいこと

角度と長さから座標へは、**cos と sin**。
