# ABC259 B - Counterclockwise Rotation

[問題ページ](https://atcoder.jp/contests/abc259/tasks/abc259_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：回転の式**

## 問題の要約

点 (a, b) を、原点を中心に反時計回りに d 度回した点を求めてください。

## 考え方

角度 θ の回転の式は、

```
a' = a cosθ − b sinθ
b' = a sinθ + b cosθ
```

です。Python の `sin` と `cos` は**ラジアン**を使うので、`radians(d)` で直します。

## 小さい例で確認

入力
```text
2 2 180
```

出力
```text
-2 -2
```

反対側に移ります。

## コード

```python
from math import cos, sin, radians

a, b, d = map(int, input().split())
t = radians(d)
print(a * cos(t) - b * sin(t), a * sin(t) + b * cos(t))
```

計算量：O(1)

## 間違えやすいところ

- 度のまま `sin` に入れると、違う値になります。

## 覚えておきたいこと

回転は**回転の式**と、ラジアンへの変換。
